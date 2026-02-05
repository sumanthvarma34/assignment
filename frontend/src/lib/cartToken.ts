const KEY = "testapp_cart_token";

export function getCartToken(): string | null {
  return localStorage.getItem(KEY);
}

export function setCartToken(token: string) {
  localStorage.setItem(KEY, token);
}

export function clearCartToken() {
  localStorage.removeItem(KEY);
}
