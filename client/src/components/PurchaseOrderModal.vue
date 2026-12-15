<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="isOpen && backlogItem" class="modal-overlay" @click="close">
        <div class="modal-container" role="dialog" aria-modal="true" @click.stop>
          <div class="modal-header">
            <h3 class="modal-title">
              {{ isView ? t('purchaseOrder.viewTitle') : t('purchaseOrder.createTitle') }}
            </h3>
            <button class="close-button" :aria-label="t('common.close')" @click="close">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
                <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
            </button>
          </div>

          <!-- View mode: read-only details of the existing PO -->
          <template v-if="isView">
            <div class="modal-body">
              <div v-if="!po" class="error-banner">{{ t('purchaseOrder.noPurchaseOrder') }}</div>
              <template v-else>
                <div class="po-header">
                  <div class="po-title-section">
                    <h4 class="item-name">{{ translateProductName(backlogItem.item_name) }}</h4>
                    <div class="item-sku">{{ t('purchaseOrder.sku') }}: {{ backlogItem.item_sku }}</div>
                  </div>
                  <span class="status-badge" :class="statusClass(po.status)">{{ statusLabel(po.status) }}</span>
                </div>

                <div class="info-grid">
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.poNumber') }}</div>
                    <div class="info-value mono">{{ po.id }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.orderId') }}</div>
                    <div class="info-value mono">{{ backlogItem.order_id }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.supplier') }}</div>
                    <div class="info-value">{{ po.supplier_name }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.quantity') }}</div>
                    <div class="info-value">{{ po.quantity }} {{ t('purchaseOrder.units') }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.unitCost') }}</div>
                    <div class="info-value">{{ formatCurrencyWithDecimals(po.unit_cost, currentCurrency, 2) }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.total') }}</div>
                    <div class="info-value">{{ formatCurrency(po.quantity * po.unit_cost, currentCurrency) }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.expectedDelivery') }}</div>
                    <div class="info-value">{{ formatDate(po.expected_delivery_date) }}</div>
                  </div>
                  <div class="info-item">
                    <div class="info-label">{{ t('purchaseOrder.createdDate') }}</div>
                    <div class="info-value">{{ formatDate(po.created_date) }}</div>
                  </div>
                </div>

                <div v-if="po.notes" class="notes-block">
                  <div class="info-label">{{ t('purchaseOrder.notes') }}</div>
                  <div class="info-value notes-text">{{ po.notes }}</div>
                </div>
              </template>
            </div>

            <div class="modal-footer">
              <button type="button" class="btn-secondary" @click="close">{{ t('common.close') }}</button>
            </div>
          </template>

          <!-- Create mode: shortage summary + PO form -->
          <form v-else novalidate class="po-form" @submit.prevent="submit">
            <div class="modal-body">
              <div class="po-header">
                <div class="po-title-section">
                  <h4 class="item-name">{{ translateProductName(backlogItem.item_name) }}</h4>
                  <div class="item-sku">{{ t('purchaseOrder.sku') }}: {{ backlogItem.item_sku }}</div>
                </div>
              </div>

              <div class="info-grid summary-grid">
                <div class="info-item">
                  <div class="info-label">{{ t('purchaseOrder.orderId') }}</div>
                  <div class="info-value mono">{{ backlogItem.order_id }}</div>
                </div>
                <div class="info-item">
                  <div class="info-label">{{ t('purchaseOrder.sku') }}</div>
                  <div class="info-value mono">{{ backlogItem.item_sku }}</div>
                </div>
                <div class="info-item">
                  <div class="info-label">{{ t('purchaseOrder.shortage') }}</div>
                  <div class="info-value shortage">{{ shortage }} {{ t('purchaseOrder.units') }}</div>
                </div>
              </div>

              <div class="form-grid">
                <div class="form-field full">
                  <label for="po-supplier">{{ t('purchaseOrder.supplier') }}</label>
                  <input id="po-supplier" v-model="form.supplier_name" type="text" maxlength="200"
                         :class="{ invalid: touched && errors.supplier_name }" :disabled="submitting" />
                  <div v-if="touched && errors.supplier_name" class="field-error">{{ errors.supplier_name }}</div>
                </div>

                <div class="form-field">
                  <label for="po-quantity">{{ t('purchaseOrder.quantity') }}</label>
                  <input id="po-quantity" v-model="form.quantity" type="number" min="1" step="1"
                         :class="{ invalid: touched && errors.quantity }" :disabled="submitting" />
                  <div v-if="touched && errors.quantity" class="field-error">{{ errors.quantity }}</div>
                </div>

                <div class="form-field">
                  <label for="po-unit-cost">{{ t('purchaseOrder.unitCostUsd') }}</label>
                  <input id="po-unit-cost" v-model="form.unit_cost" type="number" min="0" step="0.01"
                         :class="{ invalid: touched && errors.unit_cost }" :disabled="submitting" />
                  <div v-if="touched && errors.unit_cost" class="field-error">{{ errors.unit_cost }}</div>
                </div>

                <div class="form-field full">
                  <label for="po-date">{{ t('purchaseOrder.expectedDelivery') }}</label>
                  <input id="po-date" v-model="form.expected_delivery_date" type="date" :min="todayString"
                         :class="{ invalid: touched && errors.expected_delivery_date }" :disabled="submitting" />
                  <div v-if="touched && errors.expected_delivery_date" class="field-error">{{ errors.expected_delivery_date }}</div>
                </div>

                <div class="form-field full">
                  <label for="po-notes">{{ t('purchaseOrder.notes') }} <span class="optional">({{ t('purchaseOrder.optional') }})</span></label>
                  <textarea id="po-notes" v-model="form.notes" rows="3" maxlength="500" :disabled="submitting"></textarea>
                </div>
              </div>

              <div class="total-card">
                <div class="summary-label">{{ t('purchaseOrder.total') }}</div>
                <div class="summary-value">{{ formatCurrency(total, currentCurrency) }}</div>
              </div>

              <div v-if="submitError" class="error-banner" role="alert">{{ submitError }}</div>
            </div>

            <div class="modal-footer">
              <button type="button" class="btn-secondary" :disabled="submitting" @click="close">{{ t('common.cancel') }}</button>
              <button type="submit" class="btn-primary" :disabled="submitting">
                {{ submitting ? t('purchaseOrder.submitting') : t('purchaseOrder.submit') }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, reactive, computed, watch, onMounted, onUnmounted } from 'vue'
import { api } from '../api'
import { useI18n } from '../composables/useI18n'
import { formatCurrency, formatCurrencyWithDecimals } from '../utils/currency'

const { t, currentCurrency, currentLocale, translateProductName } = useI18n()

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false
  },
  backlogItem: {
    type: Object,
    default: null
  },
  mode: {
    type: String,
    default: 'create',
    validator: (value) => ['create', 'view'].includes(value)
  }
})

const emit = defineEmits(['close', 'po-created'])

const isView = computed(() => props.mode === 'view')
const po = computed(() => props.backlogItem?.purchase_order || null)

const shortage = computed(() => {
  if (!props.backlogItem) return 0
  return Math.max(props.backlogItem.quantity_needed - props.backlogItem.quantity_available, 0)
})

// ---- Form state ----
const form = reactive({
  supplier_name: '',
  quantity: '',
  unit_cost: '',
  expected_delivery_date: '',
  notes: ''
})
const touched = ref(false)
const submitting = ref(false)
const submitError = ref('')

// Local-time YYYY-MM-DD (toISOString would use UTC and can be off by a day)
const todayString = computed(() => {
  const d = new Date()
  const pad = (n) => String(n).padStart(2, '0')
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`
})

const resetForm = () => {
  form.supplier_name = ''
  form.quantity = shortage.value > 0 ? shortage.value : ''
  form.unit_cost = ''
  form.expected_delivery_date = ''
  form.notes = ''
  touched.value = false
  submitting.value = false
  submitError.value = ''
}

// Reset whenever the modal opens or a different backlog item is chosen.
// Not reset on re-render of the same item so typed values survive.
watch(
  () => [props.isOpen, props.backlogItem?.id],
  ([open]) => {
    if (open) resetForm()
  },
  { immediate: true }
)

// v-model on number inputs yields numbers or '' - coerce explicitly
const quantityNum = computed(() => Number(form.quantity))
const unitCostNum = computed(() => Number(form.unit_cost))

const errors = computed(() => {
  const e = {}
  if (!form.supplier_name.trim()) e.supplier_name = t('purchaseOrder.errors.supplierRequired')
  if (!Number.isInteger(quantityNum.value) || quantityNum.value <= 0) e.quantity = t('purchaseOrder.errors.quantityInvalid')
  if (form.unit_cost === '' || !(unitCostNum.value > 0)) e.unit_cost = t('purchaseOrder.errors.unitCostInvalid')
  if (!form.expected_delivery_date) {
    e.expected_delivery_date = t('purchaseOrder.errors.dateRequired')
  } else if (form.expected_delivery_date < todayString.value) {
    // ISO date strings compare correctly as plain strings
    e.expected_delivery_date = t('purchaseOrder.errors.datePast')
  }
  return e
})

const total = computed(() => {
  const value = quantityNum.value * unitCostNum.value
  return Number.isFinite(value) ? value : 0
})

const submit = async () => {
  if (submitting.value) return
  touched.value = true
  if (Object.keys(errors.value).length > 0) return

  submitting.value = true
  submitError.value = ''
  try {
    const payload = {
      backlog_item_id: props.backlogItem.id,
      supplier_name: form.supplier_name.trim(),
      quantity: quantityNum.value,
      unit_cost: unitCostNum.value,
      expected_delivery_date: form.expected_delivery_date
    }
    const notes = form.notes.trim()
    if (notes) payload.notes = notes
    const created = await api.createPurchaseOrder(payload)
    emit('po-created', created)
  } catch (err) {
    // FastAPI returns `detail` as a string (404/409) or a list of objects (422)
    const detail = err.response?.data?.detail
    if (typeof detail === 'string') {
      submitError.value = detail
    } else if (Array.isArray(detail)) {
      submitError.value = detail.map((d) => d.msg).join('; ')
    } else {
      submitError.value = t('purchaseOrder.errors.generic')
    }
  } finally {
    submitting.value = false
  }
}

const close = () => {
  emit('close')
}

const formatDate = (dateString) => {
  if (!dateString) return t('purchaseOrder.notAvailable')
  // Date-only strings ('YYYY-MM-DD') are parsed as UTC by Date, which shows the
  // previous day in timezones behind UTC. Build them as local dates instead.
  const dateOnly = /^(\d{4})-(\d{2})-(\d{2})$/.exec(dateString)
  const date = dateOnly
    ? new Date(Number(dateOnly[1]), Number(dateOnly[2]) - 1, Number(dateOnly[3]))
    : new Date(dateString)
  if (isNaN(date.getTime())) return dateString
  return date.toLocaleDateString(currentLocale.value === 'ja' ? 'ja-JP' : 'en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const statusKeys = ['pending', 'ordered', 'shipped', 'delivered', 'received', 'cancelled']
const statusLabel = (status) => {
  const key = String(status || '').toLowerCase()
  return statusKeys.includes(key) ? t(`purchaseOrder.status.${key}`) : (status || '')
}
const statusClass = (status) => {
  const key = String(status || '').toLowerCase()
  if (['delivered', 'received'].includes(key)) return 'success'
  if (['shipped', 'ordered'].includes(key)) return 'info'
  if (key === 'cancelled') return 'danger'
  return 'warning'
}

// Escape closes the modal; listener only acts while open
const onKeydown = (event) => {
  if (event.key === 'Escape' && props.isOpen) close()
}
onMounted(() => window.addEventListener('keydown', onKeydown))
onUnmounted(() => window.removeEventListener('keydown', onKeydown))
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: var(--overlay);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  padding: var(--space-4);
}

.modal-container {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-md);
  max-width: 640px;
  width: 100%;
  max-height: 90vh;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.po-form {
  display: flex;
  flex-direction: column;
  min-height: 0;
  flex: 1;
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
  padding: var(--space-4) var(--space-6);
  border-bottom: 1px solid var(--border);
}

.modal-title {
  font-size: var(--text-lg);
  font-weight: 600;
  color: var(--text);
}

.close-button {
  background: none;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
  padding: var(--space-2);
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
  transition: background-color 150ms ease, color 150ms ease;
}

.close-button:hover {
  background: var(--surface-muted);
  color: var(--text);
}

.close-button:focus-visible {
  outline: none;
  box-shadow: var(--focus-ring);
}

.modal-body {
  flex: 1;
  min-width: 0;
  overflow-y: auto;
  padding: var(--space-6);
}

.modal-footer {
  padding: var(--space-4) var(--space-6);
  border-top: 1px solid var(--border);
  display: flex;
  justify-content: flex-end;
  gap: var(--space-3);
}

.btn-secondary,
.btn-primary {
  padding: var(--space-2) var(--space-4);
  border-radius: var(--radius-sm);
  font-weight: 500;
  font-size: var(--text-sm);
  cursor: pointer;
  transition: background-color 150ms ease;
  font-family: inherit;
}

.btn-secondary {
  background: var(--surface);
  border: 1px solid var(--border-strong);
  color: var(--text);
}

.btn-secondary:hover:not(:disabled) {
  background: var(--surface-muted);
}

.btn-primary {
  background: var(--accent);
  border: 1px solid var(--accent);
  color: var(--on-accent);
}

.btn-primary:hover:not(:disabled) {
  background: var(--accent-hover);
}

.btn-secondary:focus-visible,
.btn-primary:focus-visible {
  outline: none;
  box-shadow: var(--focus-ring);
}

.btn-secondary:disabled,
.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.po-header {
  display: flex;
  align-items: center;
  gap: var(--space-4);
  padding-bottom: var(--space-4);
  border-bottom: 1px solid var(--border);
  margin-bottom: var(--space-4);
}

.po-title-section {
  flex: 1;
  min-width: 0;
}

.item-name {
  font-size: var(--text-xl);
  font-weight: 600;
  color: var(--text);
  margin: 0 0 var(--space-1) 0;
  overflow-wrap: anywhere;
}

.item-sku {
  font-size: var(--text-sm);
  color: var(--text-muted);
  font-family: 'Monaco', 'Courier New', monospace;
}

.status-badge {
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-sm);
  font-size: var(--text-sm);
  font-weight: 500;
  flex-shrink: 0;
}

.status-badge.success { background: var(--success-soft); color: var(--success-strong); }
.status-badge.info { background: var(--info-soft); color: var(--info-strong); }
.status-badge.warning { background: var(--warning-soft); color: var(--warning-strong); }
.status-badge.danger { background: var(--danger-soft); color: var(--danger-strong); }

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 180px), 1fr));
  gap: var(--space-4) var(--space-6);
}

.summary-grid {
  margin-bottom: var(--space-6);
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  min-width: 0;
}

.info-label {
  font-size: var(--text-sm);
  font-weight: 500;
  color: var(--text-muted);
}

.info-value {
  font-size: var(--text-base);
  color: var(--text);
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  overflow-wrap: anywhere;
}

.info-value.mono {
  font-family: 'Monaco', 'Courier New', monospace;
  color: var(--accent);
}

.info-value.shortage {
  color: var(--danger);
}

.notes-block {
  margin-top: var(--space-6);
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.notes-text {
  white-space: pre-wrap;
  font-weight: 400;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: var(--space-4);
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  min-width: 0;
}

.form-field.full {
  grid-column: 1 / -1;
}

.form-field label {
  font-size: var(--text-sm);
  font-weight: 500;
  color: var(--text-secondary);
}

.optional {
  color: var(--text-muted);
  font-weight: 400;
}

.form-field input,
.form-field textarea {
  padding: var(--space-2) var(--space-3);
  background: var(--surface);
  color: var(--text);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  font-size: var(--text-sm);
  font-family: inherit;
  width: 100%;
  box-sizing: border-box;
}

.form-field textarea {
  resize: vertical;
}

.form-field input:focus-visible,
.form-field textarea:focus-visible {
  outline: none;
  box-shadow: var(--focus-ring);
}

.form-field input:disabled,
.form-field textarea:disabled {
  background: var(--surface-muted);
  cursor: not-allowed;
}

.form-field input.invalid {
  border-color: var(--danger);
}

.field-error {
  font-size: var(--text-sm);
  color: var(--danger);
}

.total-card {
  margin-top: var(--space-6);
  padding: var(--space-4);
  border-radius: var(--radius-md);
  border: 1px solid var(--border);
  background: var(--surface-muted);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
}

.summary-label {
  font-size: var(--text-sm);
  font-weight: 500;
  color: var(--text-muted);
}

.summary-value {
  font-size: var(--text-2xl);
  font-weight: 600;
  color: var(--text);
  font-variant-numeric: tabular-nums;
}

.error-banner {
  margin-top: var(--space-4);
  padding: var(--space-3) var(--space-4);
  background: var(--danger-surface);
  border: 1px solid var(--danger-border);
  border-radius: var(--radius-sm);
  color: var(--danger-strong);
  font-size: var(--text-sm);
}

/* Modal transition animations */
.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.2s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-active .modal-container,
.modal-leave-active .modal-container {
  transition: transform 0.2s ease;
}

.modal-enter-from .modal-container,
.modal-leave-to .modal-container {
  transform: scale(0.97);
}
</style>
