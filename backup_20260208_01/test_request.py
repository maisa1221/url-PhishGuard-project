from app import app

app.testing = True
with app.test_client() as client:
    resp = client.post('/', data={'url': 'http://example.com'})
    print(resp.data.decode())
