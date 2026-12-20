from locust import HttpUser, task, constant


class Reader(HttpUser):
    host = "http://127.0.0.1:8791"
    wait_time = constant(0.5)

    @task
    def form(self):
        assert self.host == "http://127.0.0.1:8791"
        with self.client.get(
            "/forma.html", catch_response=True, allow_redirects=False
        ) as r:
            if r.status_code != 200 or "title_query" not in r.text:
                r.failure("Nedostaje obrazac")
