import requests

SAMPLE_URL = "https://jsonplaceholder.typicode.com"

#Test 1 : Get all posts
def test_get_posts():
    response = requests.get(f"{SAMPLE_URL}/posts")

    assert response.status_code == 200
    assert isinstance(response.json(),list)

#Test 2 : Get single post
def test_get_single_post():
    response = requests.get(f"{SAMPLE_URL}/posts/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1

#Test 3 : Create new post
def test_create_post():
    payload = {
        "title" : "API Testing" , 
        "body" : "Learning",
        "userId" : 1
    }

    response = requests.post(f"{SAMPLE_URL}/posts", json=payload)

    assert response.status_code == 201

#test 4 : Invalid endpoint
def test_invalid_endpoint():
    response = requests.get(f"{SAMPLE_URL}/invalid")

    assert response.status_code == 404

#edge case testing
def test_empty_post():
    payload = {}

    response = requests.post(f"{SAMPLE_URL}/posts", json=payload)

    assert response.status_code in [201,400]