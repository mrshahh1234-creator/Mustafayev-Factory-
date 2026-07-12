from rectpack import newPacker

def calculate_cutting(items, sheet_w, sheet_h):
    # Packer obyektini yaratamiz
    packer = newPacker()
    
    # Varaq o'lchamini qo'shamiz (Bin)
    packer.add_bin(sheet_w, sheet_h)
    
    # Detallarni qo'shamiz (w, h, identifier)
    for i, item in enumerate(items):
        packer.add_rect(item['w'], item['h'], rid=i)
        
    # Hisoblashni boshlaymiz
    packer.pack()
    
    # Natijalarni olamiz
    all_rects = packer.rect_list()
    return all_rects
  
