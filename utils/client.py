import requests


class DiskClient: # client for the Yandex Disk API
    def __init__(self, base_url, headers):
        self.base_url = base_url
        self.headers = headers

    def get_disk_info(self):
        return requests.get(
            self.base_url,
            headers=self.headers,
        )

    def create_folder(self, path):
        return requests.put(
            f"{self.base_url}/resources",
            headers=self.headers,
            params={"path": path},
        )

    def get_resource(self, path):
        return requests.get(
            f"{self.base_url}/resources",
            headers=self.headers,
            params={"path": path},
        )

    def copy_resource(self, from_path, to_path):
        return requests.post(
            f"{self.base_url}/resources/copy",
            headers=self.headers,
            params={
                "from": from_path,
                "path": to_path,
            },
        )

    def delete_resource(self, path):
        return requests.delete(
            f"{self.base_url}/resources",
            headers=self.headers,
            params={"path": path},
        )