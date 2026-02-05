import { useEffect, useState } from "react";
import type { OrderOut } from "../lib/contracts";
import { listOrders } from "../lib/api";
import { Link } from "react-router-dom";

export default function OrdersPage() {
  const [orders, setOrders] = useState<OrderOut[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    listOrders()
      .then(setOrders)
      .catch((e) => setError(String(e)));
  }, []);

  return (
    <div className="card">
      <h2>Orders</h2>
      {error && <p style={{ color: "crimson" }}>{error}</p>}

      {orders.length === 0 ? (
        <p>No orders yet.</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th>Order</th>
              <th>Status</th>
              <th>Total</th>
              <th>Created</th>
            </tr>
          </thead>
          <tbody>
            {orders.map((o) => (
              <tr key={o.id}>
                <td>
                  <Link to={`/orders/${o.id}`}>#{o.id}</Link>
                </td>
                <td><span className="badge">{o.status}</span></td>
                <td>${o.total.toFixed(2)}</td>
                <td className="small">{new Date(o.created_at).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
