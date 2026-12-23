import json
import azure.functions as func
from aqi import kategori

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


@app.route(route="kategori")
def cek_kategori(req: func.HttpRequest) -> func.HttpResponse:
    pm25_str = req.params.get("pm25")
    if not pm25_str:
        return func.HttpResponse(
            "Parameter pm25 wajib, contoh: ?pm25=60",
            status_code=400,
        )

    try:
        pm25 = float(pm25_str)
        hasil = kategori(pm25)
    except ValueError as e:
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=400,
            mimetype="application/json",
        )

    return func.HttpResponse(
        json.dumps({"pm25": pm25, "kategori": hasil}),
        status_code=200,
        mimetype="application/json",
    )