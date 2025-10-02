def info(a,b,**kwargs):
    return f"{a},{b},{kwargs['son2']}"

print(info(a=10,b=20,son1=34,son2=5))