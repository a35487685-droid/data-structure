def contains(bag, e):
    return e in bag

def insert(bag, e):
    bag.append(e)

def remove(bag, e):
    bag.remove(e)

    def count(bag):
        return len(bag)
    

mybag = []
insert(mybag, '휴대폰')
insert(mybag, '보조배터리')
insert(mybag, '음료수')
print('내가 가방속의 물건:',mybag)
