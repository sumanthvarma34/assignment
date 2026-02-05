import { useEffect, useState } from "react";
import type { CartOut } from "../lib/contracts";
import { getCart, upsertCartItem, removeCartItem, placeOrder } from "../lib/api";

export default function CartPage() {
  const [cart, setCart] = useState<CartOut | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function refresh() {
    setError(null);
    try {
      const c = await getCart();
      setCart(c);
    } catch (e) {
      setError(String(e));
    }
  }

  useEffect(() => {
    refresh();
  }, []);

  async function changeQty(productId: number, qty: number) {
    setBusy(true);
    setError(null);
    try {
      const updated = await upsertCartItem(productId, qty);
      setCart(updated);
    } catch (e) {
      setError(String(e));
    } finally {
      setBusy(false);
    }
  }

  async function remove(itemId: number) {
    setBusy(true);
    setError(null);
    try {
      const updated = await removeCartItem(itemId);
      setCart(updated);
    } catch (e) {
      setError(String(e));
    } finally {
      setBusy(false);
    }
  }

  async function checkout() {
    setBusy(true);
    setError(null);
    try {
      const order = await placeOrder();
      alert(`Order placed! Order ID: ${order.id}`);
      await refresh();
    } catch (e) {
      setError(String(e));
    } finally {
      setBusy(false);
    }
  }

  if (!cart) return <div className="card">Loading cart...</div>;

  return (
    <div className="card">
      <h2>Cart</h2>
      <div className="small">Cart token: {cart.token}</div>
      {error && <p style={{ color: "crimson" }}>{error}</p>}

      {cart.items.length === 0 ? (
        <p>Your cart is empty.</p>
      ) : (
        <>
          <table>
            <thead>
              <tr>
                <th>Item</th>
                <th>Price</th>
                <th style={{ width: 120 }}>Qty</th>
                <th>Total</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {cart.items.map((it) => (
                <tr key={it.id}>
                  <td>{it.name}</td>
                  <td>${it.price.toFixed(2)}</td>
                  <td>
                    <input
                      type="number"
                      min={1}
                      max={999}
                      value={it.quantity}
                      disabled={busy}
                      onChange={(e) => changeQty(it.product_id, Number(e.target.value))}
                      style={{ width: 80 }}
                    />
                  </td>
                  <td>${it.line_total.toFixed(2)}</td>
                  <td>
                    <button className="btn btnDanger" disabled={busy} onClick={() => remove(it.id)}>
                      Remove
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          <h3 style={{ textAlign: "right" }}>Total: ${cart.total.toFixed(2)}</h3>
          <div style={{ display: "flex", justifyContent: "flex-end" }}>
            <button className="btn btnPrimary" disabled={busy} onClick={checkout}>
              {busy ? "Processing..." : "Place Order"}
            </button>
          </div>
        </>
      )}
    </div>
  );
}
