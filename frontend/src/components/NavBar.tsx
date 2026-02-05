import { Link, useLocation } from "react-router-dom";

export default function NavBar() {
  const loc = useLocation();
  return (
    <div className="nav">
      <Link to="/products" aria-current={loc.pathname.startsWith("/products") ? "page" : undefined}>
        Products
      </Link>
      <Link to="/cart" aria-current={loc.pathname.startsWith("/cart") ? "page" : undefined}>
        Cart
      </Link>
      <Link to="/orders" aria-current={loc.pathname.startsWith("/orders") ? "page" : undefined}>
        Orders
      </Link>
    </div>
  );
}
