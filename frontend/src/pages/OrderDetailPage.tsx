import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import type { OrderOut, OrderStatus } from "../lib/contracts";
import { getOrder, getOrderStatus, updateOrderStatus } from "../lib/api";

const statuses: OrderStatus[] = ["PENDING", "CONFIRMED", "SHIPPED", "DELIVERED", "CANCELLED"];

export default function OrderDetailPage() {
  const { orderId } = useParams();
  const id = Number(orderId);

  const [order, setOrder] = useState<OrderOut | null>(null);
  const [status, setStatus] = useState<OrderStatus | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function refresh() {
    setError(null);
    try {
      const o = await getOrder(id);
      setOrder(o);
      const s = await getOrderStatus(id);
      setStatus(s.status);
    } catch (e) {
      setError(String(e));
    }
  }

  useEffect(() => {
    if (!Number.isFinite(id)) return;
    refresh();
    // simple polling every 3s to demonstrate tracking
    const t = setInterval(refresh, 3000);
    return () => clearInterval(t);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  async function setDemoStatus(next: OrderStatus) {
    setBusy(true);
    setError(null);
    try {
      const res = await updateOrderStatus(id, next);
      setStatus(res.status);
      await refresh();
    } catch (e) {
      setError(String(e));
    } finally {
      setBusy(false);
    }
  }

  if (!order) return <div className="card">Loading order...</div>;

  return (
    <div className="card">
      <h2>Order #{order.id}</h2>
      {error && <p style={{ color: "crimson" }}>{error}</p>}

      <p>
        Status: <span className="badge">{status ?? order.status}</span>
      </p>
      <p className="small">Created: {new Date(order.created_at).toLocaleString()}</p>

      <h3>Items</h3>
      <table>
        <thead>
          <tr>
            <th>Item</th>
            <th>Price</th>
            <th>Qty</th>
            <th>Total</th>
          </tr>
        </thead>
        <tbody>
          {order.items.map((it) => (
            <tr key={it.product_id}>
              <td>{it.name}</td>
              <td>${it.price.toFixed(2)}</td>
              <td>{it.quantity}</td>
              <td>${it.line_total.toFixed(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h3 style={{ textAlign: "right" }}>Total: ${order.total.toFixed(2)}</h3>

      <hr />
      <h3>Demo: Change status (for testing tracking)</h3>
      <div className="row">
        {statuses.map((s) => (
          <button
            key={s}
            className="btn"
            disabled={busy}
            onClick={() => setDemoStatus(s)}
            title="This calls PATCH /orders/{id}/status"
          >
            {s}
          </button>
        ))}
      </div>
      <p className="small">
        The UI polls every ~3 seconds using <code>GET /orders/{`{id}`}/status</code>.
      </p>
    </div>
  );
}
