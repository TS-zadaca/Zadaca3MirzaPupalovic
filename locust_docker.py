from locust import HttpUser, task, constant, LoadTestShape

class Reader(HttpUser):
    host = "http://obrazac:8791"
    wait_time = constant(1)

    @task
    def form(self):
        if self.host != "http://obrazac:8791":
            raise RuntimeError("Test je ograničen na privatni Docker server.")
        with self.client.get("/forma.html", catch_response=True, allow_redirects=False, timeout=5) as r:
            if r.status_code != 200 or any(field not in r.content for field in (b"title_query",b"creator_query",b"description_query")):
                r.failure("Nedostaje obrazac")

class Scenario(LoadTestShape):
    def tick(self):
        t = self.get_run_time()
        if t < 60:
            return (1, 2, 3, 3, 2, 1)[int(t // 10)], 1
        return None
