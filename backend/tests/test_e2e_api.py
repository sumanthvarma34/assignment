def test_products_list(client):
    r = client.get("/products")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert {"id", "name", "price", "sku"}.issubset(set(data[0].keys()))


def test_cart_create_add_remove_and_place_order_flow(client):
    # create cart
    r = client.post("/carts")
    assert r.status_code == 201
    cart_token = r.json()["token"]
    assert cart_token

    # list products and pick one
    products = client.get("/products").json()
    pid = products[0]["id"]

    # add item
    r = client.post(f"/carts/{cart_token}/items", json={"product_id": pid, "quantity": 2})
    assert r.status_code == 200
    cart = r.json()
    assert cart["token"] == cart_token
    assert cart["total"] > 0
    assert len(cart["items"]) == 1
    item_id = cart["items"][0]["id"]
    assert cart["items"][0]["quantity"] == 2

    # update quantity
    r = client.post(f"/carts/{cart_token}/items", json={"product_id": pid, "quantity": 3})
    assert r.status_code == 200
    cart = r.json()
    assert cart["items"][0]["quantity"] == 3

    # remove item
    r = client.delete(f"/carts/{cart_token}/items/{item_id}")
    assert r.status_code == 200
    cart = r.json()
    assert cart["items"] == []
    assert cart["total"] == 0

    # add again and place order
    client.post(f"/carts/{cart_token}/items", json={"product_id": pid, "quantity": 1})

    r = client.post("/orders", json={"cart_token": cart_token})
    assert r.status_code == 201
    order = r.json()
    assert order["cart_token"] == cart_token
    assert order["status"] == "PENDING"
    assert len(order["items"]) == 1

    order_id = order["id"]

    # cart should be empty now
    r = client.get(f"/carts/{cart_token}")
    assert r.status_code == 200
    assert r.json()["items"] == []

    # track status
    r = client.get(f"/orders/{order_id}/status")
    assert r.status_code == 200
    assert r.json()["status"] == "PENDING"

    # update status (demo endpoint)
    r = client.patch(f"/orders/{order_id}/status", json={"status": "SHIPPED"})
    assert r.status_code == 200
    assert r.json()["status"] == "SHIPPED"

    r = client.get(f"/orders/{order_id}/status")
    assert r.json()["status"] == "SHIPPED"


def test_place_order_empty_cart_fails(client):
    cart_token = client.post("/carts").json()["token"]
    r = client.post("/orders", json={"cart_token": cart_token})
    assert r.status_code == 400
    assert r.json()["detail"] == "Cart is empty"
