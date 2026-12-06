# REST API

Base path: `/api/v1`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/sales` | Paginated sales list; supports `page`, `per_page`, `search`, `region`, `product`, `start_date`, `end_date` |
| POST | `/sales` | Create a sale |
| DELETE | `/sales/{id}` | Delete a sale |
| GET | `/analytics/overview` | KPI totals |
| GET | `/analytics/monthly` | Monthly revenue series |
| GET | `/analytics/breakdown/{field}` | Group by product, region, category or channel |

Example POST body:

```json
{
  "order_date": "2026-05-10",
  "product": "Laptop Pro",
  "category": "Computers",
  "region": "North",
  "country": "Germany",
  "quantity": 2,
  "unit_price": 899.00,
  "customer_type": "Returning",
  "channel": "Online"
}
```
