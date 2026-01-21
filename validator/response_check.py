def valid(response):
    return response and len(response.split()) <= 120
