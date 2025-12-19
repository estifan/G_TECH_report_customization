// Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt
frappe.query_reports["Customer Details"] = {
    "filters": [
		{
            "fieldname": "customer",
            "label": __("Customer Name"),
            "fieldtype": "Link",
            "options": "Customer"
        },
        {
            "fieldname": "customer_group",
            "label": __("Customer Group"),
            "fieldtype": "Link",
            "options": "Customer Group"
        },
        {
            "fieldname": "industry",
            "label": __("Industry"),
            "fieldtype": "Link",
            "options": "Industry Type"
        },
    ]
};
