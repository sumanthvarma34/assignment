import type { ProductOut, CartCreateResponse, CartOut, OrderOut, OrderStatusOut, OrderStatus } from "./contracts";
import { getCartToken, setCartToken } from "./cartToken";

const API_BASE = "http://localhost:8000";

async function http<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...(init?.headers || {}) },
    ...init
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`HTTP ${res.status}: ${text}`);
  }
  return (await res.json()) as T;
}

export async function listProducts(): Promise<ProductOut[]> {
  return http<ProductOut[]>("/products");
}

export async function ensureCart(): Promise<string> {
  const existing = getCartToken();
  if (existing) return existing;

  const created = await http<CartCreateResponse>("/carts", { method: "POST" });
  setCartToken(created.token);
  return created.token;
}

export async function getCart(): Promise<CartOut> {
  const token = await ensureCart();
  return http<CartOut>(`/carts/${token}`);
}

export async function upsertCartItem(product_id: number, quantity: number): Promise<CartOut> {
  const token = await ensureCart();
  return http<CartOut>(`/carts/${token}/items`, {
    method: "POST",
    body: JSON.stringify({ product_id, quantity })
  });
}

export async function removeCartItem(itemId: number): Promise<CartOut> {
  const token = await ensureCart();
  return http<CartOut>(`/carts/${token}/items/${itemId}`, { method: "DELETE" });
}

export async function placeOrder(): Promise<OrderOut> {
  const token = await ensureCart();
  return http<OrderOut>("/orders", {
    method: "POST",
    body: JSON.stringify({ cart_token: token })
  });
}

export async function listOrders(): Promise<OrderOut[]> {
  return http<OrderOut[]>("/orders");
}

export async function getOrder(orderId: number): Promise<OrderOut> {
  return http<OrderOut>(`/orders/${orderId}`);
}

export async function getOrderStatus(orderId: number): Promise<OrderStatusOut> {
  return http<OrderStatusOut>(`/orders/${orderId}/status`);
}

// Demo endpoint for status updates (to test the tracking UI)
export async function updateOrderStatus(orderId: number, status: OrderStatus): Promise<OrderStatusOut> {
  return http<OrderStatusOut>(`/orders/${orderId}/status`, {
    method: "PATCH",
    body: JSON.stringify({ status })
  });
}
