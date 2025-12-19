// Copyright (c) 2015, Frappe Technologies Pvt. Ltd. and Contributors
// License: GNU General Public License v3. See license.txt

frappe.query_reports["Delivery Note Trends"] = $.extend({}, erpnext.sales_trends_filters);

frappe.query_reports["Delivery Note Trends"].filters =
    frappe.query_reports["Delivery Note Trends"].filters.concat([
        {
            fieldname: "cost_center",
            label: __("Cost Center"),
            fieldtype: "Link",
            options: "Cost Center",
            width: "80"
        },
        {
            fieldname: "project",
            label: __("Project"),
            fieldtype: "Link",
            options: "Project",
            width: "80"
        }
    ]);

