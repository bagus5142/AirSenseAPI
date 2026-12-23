def kategori(pm25: float) -> str:
    if pm25 < 0:
        raise ValueError("Nilai PM2.5 tidak boleh negatif")
    if pm25 <= 15.5:
        return "baik"
    elif pm25 <= 55.4:
        return "sedang"
    elif pm25 <= 150.4:
        return "tidak sehat"
    elif pm25 <= 250.4:
        return "sangat tidak sehat"
    else:
        return "berbahaya"