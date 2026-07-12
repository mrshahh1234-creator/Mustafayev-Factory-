# Oddiy test funksiyasi: 200x300 lik 5 ta detallni 1000x1000 lik varaqqa joylash
def run_test():
    items = [{'w': 200, 'h': 300} for _ in range(5)]
    sheet_w, sheet_h = 1000, 1000
    
    results = calculate_cutting(items, sheet_w, sheet_h)
    
    for rect in results:
        b, x, y, w, h, rid = rect
        print(f"Detall {rid}: X={x}, Y={y}, O'lcham={w}x{h}")

# run_test() ni chaqirib natijani konsolda ko'rishingiz mumkin

