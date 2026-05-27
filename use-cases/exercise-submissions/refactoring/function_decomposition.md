# Function Decomposition Exercise (Python Version)

## Selected Function

This exercise uses the **Report Generation Function with Multiple Data Transformations** written in Python.

---

# 1. Identifying Distinct Responsibilities

The original `generate_sales_report()` function handles too many responsibilities at once.

## Responsibilities Identified

1. Input validation
2. Date range parsing and filtering
3. Generic filtering logic
4. Empty dataset handling
5. Summary metric calculations
6. Data grouping
7. Detailed transaction enrichment
8. Forecast generation
9. Chart generation
10. Output formatting/exporting

This violates the Single Responsibility Principle (SRP) and makes the function difficult to maintain and test.

---

# 2. Decomposition Plan

## Proposed Helper Functions

| Helper Function | Responsibility |
|---|---|
| `validate_report_inputs()` | Validate input arguments |
| `filter_by_date_range()` | Apply date filtering |
| `apply_filters()` | Apply additional filters |
| `calculate_summary_metrics()` | Calculate totals and averages |
| `group_sales_data()` | Group sales by category |
| `build_base_report()` | Create base report structure |
| `build_detailed_transactions()` | Add calculated transaction fields |
| `generate_forecast_data()` | Build forecast data |
| `generate_chart_data()` | Generate chart datasets |
| `export_report()` | Export report to selected format |

---

# 3. Refactored Code

```python
from datetime import datetime


def validate_report_inputs(sales_data, report_type, output_format):
    if not sales_data or not isinstance(sales_data, list):
        raise ValueError("Sales data must be a non-empty list")

    valid_report_types = ['summary', 'detailed', 'forecast']

    if report_type not in valid_report_types:
        raise ValueError(
            "Report type must be 'summary', 'detailed', or 'forecast'"
        )

    valid_formats = ['pdf', 'excel', 'html', 'json']

    if output_format not in valid_formats:
        raise ValueError(
            "Output format must be 'pdf', 'excel', 'html', or 'json'"
        )


def filter_by_date_range(sales_data, date_range):
    if not date_range:
        return sales_data

    if 'start' not in date_range or 'end' not in date_range:
        raise ValueError(
            "Date range must include 'start' and 'end' dates"
        )

    start_date = datetime.strptime(
        date_range['start'],
        '%Y-%m-%d'
    )

    end_date = datetime.strptime(
        date_range['end'],
        '%Y-%m-%d'
    )

    if start_date > end_date:
        raise ValueError(
            "Start date cannot be after end date"
        )

    filtered_data = []

    for sale in sales_data:
        sale_date = datetime.strptime(
            sale['date'],
            '%Y-%m-%d'
        )

        if start_date <= sale_date <= end_date:
            filtered_data.append(sale)

    return filtered_data


def apply_filters(sales_data, filters):
    if not filters:
        return sales_data

    filtered_data = sales_data

    for key, value in filters.items():
        if isinstance(value, list):
            filtered_data = [
                sale for sale in filtered_data
                if sale.get(key) in value
            ]
        else:
            filtered_data = [
                sale for sale in filtered_data
                if sale.get(key) == value
            ]

    return filtered_data


def calculate_summary_metrics(sales_data):
    total_sales = sum(
        sale['amount']
        for sale in sales_data
    )

    return {
        'total_sales': total_sales,
        'transaction_count': len(sales_data),
        'average_sale': total_sales / len(sales_data),
        'max_sale': max(
            sales_data,
            key=lambda x: x['amount']
        ),
        'min_sale': min(
            sales_data,
            key=lambda x: x['amount']
        )
    }


def group_sales_data(sales_data, grouping):
    if not grouping:
        return None

    grouped_data = {}

    for sale in sales_data:
        key = sale.get(grouping, 'Unknown')

        if key not in grouped_data:
            grouped_data[key] = {
                'count': 0,
                'total': 0,
                'items': []
            }

        grouped_data[key]['count'] += 1
        grouped_data[key]['total'] += sale['amount']
        grouped_data[key]['items'].append(sale)

    for key in grouped_data:
        group = grouped_data[key]

        group['average'] = (
            group['total'] / group['count']
        )

    return grouped_data


def build_base_report(
        report_type,
        date_range,
        filters,
        metrics):

    return {
        'report_type': report_type,
        'date_generated': datetime.now().strftime(
            '%Y-%m-%d %H:%M:%S'
        ),
        'date_range': date_range,
        'filters': filters,
        'summary': {
            'total_sales': metrics['total_sales'],
            'transaction_count':
                metrics['transaction_count'],
            'average_sale':
                metrics['average_sale'],
            'max_sale': {
                'amount':
                    metrics['max_sale']['amount'],
                'date':
                    metrics['max_sale']['date'],
                'details':
                    metrics['max_sale']
            },
            'min_sale': {
                'amount':
                    metrics['min_sale']['amount'],
                'date':
                    metrics['min_sale']['date'],
                'details':
                    metrics['min_sale']
            }
        }
    }


def build_detailed_transactions(sales_data):
    transactions = []

    for sale in sales_data:
        transaction = dict(sale)

        if 'tax' in sale:
            transaction['pre_tax'] = (
                sale['amount'] - sale['tax']
            )

        if 'cost' in sale:
            transaction['profit'] = (
                sale['amount'] - sale['cost']
            )

            transaction['margin'] = (
                transaction['profit']
                / sale['amount']
            ) * 100

        transactions.append(transaction)

    return transactions


def generate_forecast_data(sales_data):
    monthly_sales = {}

    for sale in sales_data:
        sale_date = datetime.strptime(
            sale['date'],
            '%Y-%m-%d'
        )

        month_key = (
            f"{sale_date.year}"
            f"-{sale_date.month:02d}"
        )

        monthly_sales[month_key] = (
            monthly_sales.get(month_key, 0)
            + sale['amount']
        )

    sorted_months = sorted(monthly_sales.keys())

    growth_rates = []

    for i in range(1, len(sorted_months)):
        prev_amount = monthly_sales[
            sorted_months[i - 1]
        ]

        curr_amount = monthly_sales[
            sorted_months[i]
        ]

        if prev_amount > 0:
            growth_rate = (
                (curr_amount - prev_amount)
                / prev_amount
            ) * 100

            growth_rates.append(growth_rate)

    avg_growth_rate = (
        sum(growth_rates) / len(growth_rates)
        if growth_rates else 0
    )

    return {
        'monthly_sales': monthly_sales,
        'average_growth_rate': avg_growth_rate
    }


def generate_chart_data(sales_data):
    date_sales = {}

    for sale in sales_data:
        date_sales[sale['date']] = (
            date_sales.get(sale['date'], 0)
            + sale['amount']
        )

    return {
        'sales_over_time': {
            'labels': sorted(date_sales.keys()),
            'data': [
                date_sales[d]
                for d in sorted(date_sales.keys())
            ]
        }
    }


def export_report(
        report_data,
        output_format,
        include_charts):

    if output_format == 'json':
        return report_data

    if output_format == 'html':
        return _generate_html_report(
            report_data,
            include_charts
        )

    if output_format == 'excel':
        return _generate_excel_report(
            report_data,
            include_charts
        )

    if output_format == 'pdf':
        return _generate_pdf_report(
            report_data,
            include_charts
        )


def generate_sales_report(
        sales_data,
        report_type='summary',
        date_range=None,
        filters=None,
        grouping=None,
        include_charts=False,
        output_format='pdf'):

    validate_report_inputs(
        sales_data,
        report_type,
        output_format
    )

    sales_data = filter_by_date_range(
        sales_data,
        date_range
    )

    sales_data = apply_filters(
        sales_data,
        filters
    )

    if not sales_data:
        return {
            "message":
                "No data matches the specified criteria",
            "data": []
        }

    metrics = calculate_summary_metrics(
        sales_data
    )

    report_data = build_base_report(
        report_type,
        date_range,
        filters,
        metrics
    )

    if grouping:
        report_data['grouping'] = (
            group_sales_data(
                sales_data,
                grouping
            )
        )

    if report_type == 'detailed':
        report_data['transactions'] = (
            build_detailed_transactions(
                sales_data
            )
        )

    if report_type == 'forecast':
        report_data['forecast'] = (
            generate_forecast_data(
                sales_data
            )
        )

    if include_charts:
        report_data['charts'] = (
            generate_chart_data(
                sales_data
            )
        )

    return export_report(
        report_data,
        output_format,
        include_charts
    )
```

---

# 4. Testing Strategy

## Unit Tests

The following helper functions should have isolated unit tests:

- `validate_report_inputs()`
- `filter_by_date_range()`
- `apply_filters()`
- `calculate_summary_metrics()`
- `group_sales_data()`
- `generate_forecast_data()`

## Example Pytest Test

```python
def test_summary_metrics():
    sales = [
        {"amount": 100},
        {"amount": 200}
    ]

    metrics = calculate_summary_metrics(sales)

    assert metrics["total_sales"] == 300
    assert metrics["transaction_count"] == 2
    assert metrics["average_sale"] == 150
```

## Integration Testing

Integration tests should confirm that:

- outputs remain unchanged after refactoring
- grouping still works correctly
- forecast calculations remain accurate
- detailed reports still contain derived fields

---

# 5. Benefits of Refactoring

## Improved Readability

The main function now acts as a workflow coordinator:

```python
validate
filter
calculate
build
export
```

This is much easier to understand than a large monolithic function.

---

## Improved Maintainability

Each helper function now has:

- one responsibility
- smaller scope
- isolated logic
- easier debugging

Changes to one feature are less likely to break unrelated behavior.

---

## Improved Testability

Previously, testing required executing the entire function.

Now:
- each helper function can be tested independently
- bugs can be isolated faster
- edge cases are easier to cover

---

## Improved Reusability

The following functions are highly reusable:

- `apply_filters()`
- `group_sales_data()`
- `calculate_summary_metrics()`

These utilities could be reused in:
- dashboards
- analytics APIs
- ETL pipelines
- reporting services

---

# 6. Reflection Questions

## How did breaking down the function improve readability and maintainability?

Breaking the function into smaller helper functions separated concerns clearly. The main function became easier to follow because it focuses on orchestration instead of implementation details.

---

## What was the most challenging part of decomposing the function?

The most difficult part was separating tightly coupled logic, especially forecast generation and report assembly. Some operations shared intermediate data structures, which required careful boundary definition.

---

## Which extracted function would be most reusable in other contexts?

`apply_filters()` and `calculate_summary_metrics()` are the most reusable because they are generic utilities that can support multiple analytics and reporting scenarios.