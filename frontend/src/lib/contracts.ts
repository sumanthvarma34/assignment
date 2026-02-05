// This mirrors the FastAPI response models (basic contract)
// Backend OpenAPI is available at http://localhost:8000/openapi.json

export type ProductOut = {
  id: number;
  name: string;
  description: string;
  price: number;
  sku: string;
  created_at: string;
};

export type CartCreateResponse = { token: string };

export type CartItemOut = {
  id: number;
  product_id: number;
  quantity: number;
  name: string;
  price: number;
  line_total: number;
};

export type CartOut = {
  token: string;
  items: CartItemOut[];
  total: number;
};

export type OrderStatus = "PENDING" | "CONFIRMED" | "SHIPPED" | "DELIVERED" | "CANCELLED";

export type OrderItemOut = {
  product_id: number;
  name: string;
  price: number;
  quantity: number;
  line_total: number;
};

export type OrderOut = {
  id: number;
  cart_token: string;
  status: OrderStatus;
  created_at: string;
  items: OrderItemOut[];
  total: number;
};

export type OrderStatusOut = {
  order_id: number;
  status: OrderStatus;
};
