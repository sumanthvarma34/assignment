import { useEffect, useState } from "react";
import type { ProductOut } from "../lib/contracts";
import { listProducts, upsertCartItem } from "../lib/api";

export default function ProductsPage() {
  const [products, setProducts] = useState<ProductOut[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [busyId, setBusyId] = useState<number | null>(null);

  useEffect(() => {
    listProducts()
      .then(setProducts)
      .catch((e) => setError(String(e)));
  }, []);

  async function addToCart(pid: number) {
    setBusyId(pid);
    setError(null);
    try {
      await upsertCartItem(pid, 1);
      alert("Added to cart");
    } catch (e) {
      setError(String(e));
    } finally {
      setBusyId(null);
    }
  }

  return (
    <div className="card">
      <h2>Products</h2>
      {error && <p style={{ color: "crimson" }}>{error}</p>}
      <div className="row">
        {products.map((p) => (
          <div key={p.id} className="card" style={{ width: 280 }}>
            <div style={{ display: "flex", justifyContent: "space-between", gap: 10 }}>
              <strong>{p.name}</strong>
              <span className="badge">${p.price.toFixed(2)}</span>
            </div>
            <p className="small">{p.description}</p>
            <button
              className="btn btnPrimary"
              disabled={busyId === p.id}
              onClick={() => addToCart(p.id)}
            >
              {busyId === p.id ? "Adding..." : "Add to Cart"}
            </button>
            <div className="small" style={{ marginTop: 8 }}>SKU: {p.sku}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
