from django.http import HttpResponseRedirect


def see(url):
    r = HttpResponseRedirect(url)
    r.status_code = 303
    return r


class Private:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, r):
        response = self.get_response(r)
        if not r.path.startswith(("/static/", "/media/")):
            response["Cache-Control"] = "no-store"
            response["Referrer-Policy"] = (
                "no-referrer"
                if r.path.startswith(("/track/", "/receipt/"))
                else "same-origin"
            )
        if r.method == "POST" and response.status_code == 302:
            response.status_code = 303
        return response
