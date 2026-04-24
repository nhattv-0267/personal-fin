import { defineStore } from 'pinia'
import { exportExcel } from '../api/export'

export const useExportStore = defineStore('export', {
  actions: {
    async exportToExcel() {
      const { data } = await exportExcel()
      // Download logic
      const url = window.URL.createObjectURL(new Blob([data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', 'finance-report.xlsx')
      document.body.appendChild(link)
      link.click()
      link.remove()
    },
  },
})
