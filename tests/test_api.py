from django.core.cache import cache
from rest_framework.test import APITestCase


class ApiTests(APITestCase):
    def setUp(self):
        cache.clear()

    def login(self, email):
        data = {"name": "Test User", "email": email, "password": "Str0ng!Passw0rd"}
        self.assertEqual(self.client.post("/api/auth/register/", data).status_code, 201)
        res = self.client.post("/api/auth/login/", data)
        self.assertEqual(res.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {res.data['access']}")

    def call(self, method, url, status, data=None):
        res = getattr(self.client, method)(url, data, format="json")
        self.assertEqual(res.status_code, status, getattr(res, "data", None))
        return res.data

    def test_full_flow_and_access_control(self):
        self.call("get", "/api/patients/", 401)
        self.login("a@example.com")
        patient = {"name": "Asha", "age": 30, "gender": "female"}
        doctor = {"name": "Dr Rao", "specialization": "Cardiology", "email": "rao@example.com"}
        p = self.call("post", "/api/patients/", 201, patient)["id"]
        d = self.call("post", "/api/doctors/", 201, doctor)["id"]
        self.call("post", "/api/doctors/", 400, doctor)
        self.call("post", "/api/patients/", 400, {**patient, "age": 500})
        for base, pk, body in (("patients", p, patient), ("doctors", d, doctor)):
            self.call("get", f"/api/{base}/", 200)
            self.call("get", f"/api/{base}/{pk}/", 200)
            self.call("put", f"/api/{base}/{pk}/", 200, body)
        m = self.call("post", "/api/mappings/", 201, {"patient": p, "doctor": d})["id"]
        self.call("post", "/api/mappings/", 400, {"patient": p, "doctor": d})
        self.assertEqual(self.call("get", "/api/mappings/", 200)["count"], 1)
        self.assertEqual(self.call("get", f"/api/mappings/{p}/", 200)["count"], 1)

        owner = self.client._credentials
        self.login("b@example.com")
        self.call("get", f"/api/patients/{p}/", 404)
        self.call("get", f"/api/mappings/{p}/", 404)
        self.call("delete", f"/api/mappings/{m}/", 404)
        self.call("post", "/api/mappings/", 400, {"patient": p, "doctor": d})
        self.call("delete", f"/api/doctors/{d}/", 403)

        self.client.credentials(**owner)
        self.call("delete", f"/api/mappings/{m}/", 204)
        self.call("delete", f"/api/patients/{p}/", 204)
        self.call("delete", f"/api/doctors/{d}/", 204)
