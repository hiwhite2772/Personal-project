import json

def goi_api(respond_text, status_code):
    try:
        if status_code != 200:
            raise ConnectionError(f"Lỗi kết nối, mã trạng thái {status_code}")
        data = json.loads(respond_text)
        return data
    except ConnectionError as e:
        print("Thất bại:", e)
    except json.JSONDecodeError:
        print("Thất bại: dữ liệu JSON không hợp lệ")
    return None
    
print("Kết quả:", goi_api('{\"ok\": true}', 200))
print("Kết quả:", goi_api('', 404))

_cache = {}

def lay_du_lieu(endpoint):
    if endpoint in _cache:
        print(f"[CACHE] Lấy \'{endpoint}\' từ bộ nhớ đệm")
        return _cache[endpoint]
    print(f"[API] gọi thật cho \'{endpoint}\'")
    data = json.loads('{"endpoint": "%s", "gia_tri": 42}' % endpoint)
    _cache[endpoint] = data
    return data

lay_du_lieu("/thoi-tiet")
lay_du_lieu("/thoi-tiet")
lay_du_lieu("/ty-gia")