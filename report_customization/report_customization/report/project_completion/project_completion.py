# Copyright (c) 2025
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt

def execute(filters=None):
    if not filters:
        filters = {}

    columns = get_columns()
    data = get_data(filters)
    chart = get_chart_data(data)
    return columns, data, None, chart


def get_columns():
    return [
        {"label": _("Project ID"), "fieldname": "name", "fieldtype": "Link", "options": "Project", "width": 120},
        {"label": _("Project Name"), "fieldname": "project_name", "fieldtype": "Data", "width": 200},
        {"label": _("Status"), "fieldname": "status", "fieldtype": "Data", "width": 120},
        {"label": _("% Completed"), "fieldname": "percent_complete", "fieldtype": "Percent", "width": 120},
        {"label": _("Expected Start Date"), "fieldname": "expected_start_date", "fieldtype": "Date", "width": 130},
        {"label": _("Expected End Date"), "fieldname": "expected_end_date", "fieldtype": "Date", "width": 130},
        {"label": _("Company"), "fieldname": "company", "fieldtype": "Link", "options": "Company", "width": 150},
    ]


def get_data(filters):
    conditions = []

    if filters.get("status"):
        conditions.append("status = %(status)s")
    if filters.get("project"):
        conditions.append("name = %(project)s")
    if filters.get("min_percent"):
        conditions.append("percent_complete >= %(min_percent)s")
    if filters.get("max_percent"):
        conditions.append("percent_complete <= %(max_percent)s")
    if filters.get("from_date") and filters.get("to_date"):
        conditions.append("(expected_start_date BETWEEN %(from_date)s AND %(to_date)s)")
    elif filters.get("from_date"):
        conditions.append("expected_start_date >= %(from_date)s")
    elif filters.get("to_date"):
        conditions.append("expected_start_date <= %(to_date)s")

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""

    return frappe.db.sql(f"""
        SELECT
            name,
            project_name,
            status,
            percent_complete,
            expected_start_date,
            expected_end_date,
            company
        FROM `tabProject`
        {where_clause}
        ORDER BY creation DESC
    """, filters, as_dict=True)


def get_chart_data(data):
    if not data:
        return None

    # Count projects by status
    status_count = {}
    for d in data:
        status_count[d.status] = status_count.get(d.status, 0) + 1

    return {
        "data": {
            "labels": list(status_count.keys()),
            "datasets": [{"name": _("Projects"), "values": list(status_count.values())}]
        },
        "type": "donut",
        "colors": ["#36A2EB", "#4BC0C0", "#FF6384", "#FF9F40"]
    }
