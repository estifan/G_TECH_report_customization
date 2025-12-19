// Copyright (c) 2015, Frappe Technologies Pvt. Ltd.
// License: GNU General Public License v3. See license.txt

frappe.query_reports["Purchase Invoice Trends"] = $.extend({}, erpnext.purchase_trends_filters);

frappe.query_reports["Purchase Invoice Trends"]["filters"].push(
	{
		fieldname: "cost_center",
		label: __("Cost Center"),
		fieldtype: "Link",
		options: "Cost Center",
		reqd: 0,
	},
	{
		fieldname: "project",
		label: __("Project"),
		fieldtype: "Link",
		options: "Project",
		reqd: 0,
	}
);
