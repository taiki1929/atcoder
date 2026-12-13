a = True
b = False
c = True

# ここから先は変更しないこと

assert (a is True) or (a is False)
assert (b is True) or (b is False)
assert (c is True) or (c is False)

if a:
    print("At", end="")
else:
    print("Yo", end="")
#and は「両方 True のときだけ True」
if not a and b:
    print("Bo", end="")
else:
    print("Co", end="")
    
#True and False and True	False（bが False なので）
if a and b and c:
    print("foo!", end="")
    
#True and False	そのまま	False
elif True and False:
    print("year!", end="")
    
#False or True	True
elif not a or c:
    print("der", end="")

print("")
