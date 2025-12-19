import os
import shutil


def copy_and_replace(source_path, destination_path):
    if os.path.exists(destination_path):
        os.remove(destination_path)
    shutil.copy2(source_path, destination_path)

def after_install():
    print('This is custom app running')
    current_working_directory = os.getcwd()
    print(current_working_directory)
  
    source_file = '../apps/report_customization/report_customization/report_customization/sales_analytics.js'
    destination_file = '../apps/erpnext/erpnext/selling/report/sales_analytics/sales_analytics.js'
    copy_and_replace(source_file, destination_file)
    
    source_file = '../apps/report_customization/report_customization/report_customization/sales_analytics.py'
    destination_file = '../apps/erpnext/erpnext/selling/report/sales_analytics/sales_analytics.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/sales_order_analysis.js'
    destination_file = '../apps/erpnext/erpnext/selling/report/sales_order_analysis/sales_order_analysis.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/sales_order_analysis.py'
    destination_file = '../apps/erpnext/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/quotation_trends.js'
    destination_file = '../apps/erpnext/erpnext/selling/report/quotation_trends/quotation_trends.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/trends.py'
    destination_file = '../apps/erpnext/erpnext/controllers/trends.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/delivery_note_trends.js'
    destination_file = '../apps/erpnext/erpnext/stock/report/delivery_note_trends/delivery_note_trends.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/sales_invoice_trends.js'
    destination_file = '../apps/erpnext/erpnext/accounts/report/sales_invoice_trends/sales_invoice_trends.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/project_wise_stock_tracking.py'
    destination_file = '../apps/erpnext/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/project_billing_summary.js'
    destination_file = '../apps/erpnext/erpnext/projects/report/project_billing_summary/project_billing_summary.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/billing_summary.py'
    destination_file = '../apps/erpnext/erpnext/projects/report/project_billing_summary/billing_summary.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/purchase_analytics.js'
    destination_file = '../apps/erpnext/erpnext/buying/report/purchase_analytics/purchase_analytics.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/purchase_order_analysis.js'
    destination_file = '../apps/erpnext/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/purchase_order_analysis.py'
    destination_file = '../apps/erpnext/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/requested_items_to_order_and_recieve.js'
    destination_file = '../apps/erpnext/erpnext/buying/report/requested_items_to_order_and_recieve/requested_items_to_order_and_recieve.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/requested_items_to_order_and_recieve.py'
    destination_file = '../apps/erpnext/erpnext/buying/report/requested_items_to_order_and_recieve/requested_items_to_order_and_recieve.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/purchase_order_trends.js'
    destination_file = '../apps/erpnext/erpnext/buying/report/purchase_order_trends/purchase_order_trends.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/purchase_order_trends.py'
    destination_file = '../apps/erpnext/erpnext/buying/report/purchase_order_trends/purchase_order_trends.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/purchase_invoice_trends.js'
    destination_file = '../apps/erpnext/erpnext/accounts/report/purchase_order_trends/purchase_invoice_trends.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/supplier_quotation_comparison.js'
    destination_file = '../apps/erpnext/erpnext/accounts/report/purchase_order_trends/supplier_quotation_comparison.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/supplier_quotation_comparison.py'
    destination_file = '../apps/erpnext/erpnext/accounts/report/purchase_order_trends/supplier_quotation_comparison.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/stock_ageing.js'
    destination_file = '../apps/erpnext/erpnext/stock/report/stock_ageing/stock_ageing.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/stock_ageing.py'
    destination_file = '../apps/erpnext/erpnext/stock/report/stock_ageing/stock_ageing.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/stock_analytics.js'
    destination_file = '../apps/erpnext/erpnext/stock/report/stock_analytics/stock_analytics.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/stock_analytics.py'
    destination_file = '../apps/erpnext/erpnext/stock/report/stock_analytics/stock_analytics.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/stock_projected_qty.js'
    destination_file = '../apps/erpnext/erpnext/stock/report/stock_projected_qty/stock_projected_qty.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/stock_projected_qty.py'
    destination_file = '../apps/erpnext/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/delayed_tasks_summary.js'
    destination_file = '../apps/erpnext/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.js'
    copy_and_replace(source_file, destination_file)

    source_file = '../apps/report_customization/report_customization/report_customization/delayed_tasks_summary.py'
    destination_file = '../apps/erpnext/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py'
    copy_and_replace(source_file, destination_file)

    os.system('bench build')