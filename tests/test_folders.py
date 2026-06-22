import time
import uuid


def test_auth(client): # check if the token is valid
    response = client.get_disk_info()
    assert response.status_code == 200, response.text


def test_create_and_get_folder(client): # create and get a folder
    folder_name = f"test_{uuid.uuid4().hex[:8]}"
    folder_path = f"/{folder_name}"

    response = client.create_folder(folder_path)
    assert response.status_code == 201, response.text

    response = client.get_resource(folder_path)
    assert response.status_code == 200, response.text
    assert response.json()["type"] == "dir"

    client.delete_resource(folder_path)


def test_copy_folder(client): # copy a folder
    folder_name = f"test_{uuid.uuid4().hex[:8]}"

    source_path = f"/{folder_name}"
    copy_path = f"/{folder_name}_copy"
    client.create_folder(source_path)

    response = client.copy_resource(source_path, copy_path)
    assert response.status_code in (201, 202), response.text

    response_source = client.get_resource(source_path)
    response_copy = client.get_resource(copy_path)

    assert response_source.status_code == 200, response_source.text
    assert response_copy.status_code == 200, response_copy.text

    assert response_source.json()["type"] == "dir"
    assert response_copy.json()["type"] == "dir"

    client.delete_resource(source_path)
    client.delete_resource(copy_path)


def test_delete_folder(client): # delete a folder
    folder_name = f"test_{uuid.uuid4().hex[:8]}"
    folder_path = f"/{folder_name}"
    client.create_folder(folder_path)
    response = client.delete_resource(folder_path)
    assert response.status_code in (202, 204), response.text

    time.sleep(1)

    response = client.get_resource(folder_path)                           
    assert response.status_code == 404