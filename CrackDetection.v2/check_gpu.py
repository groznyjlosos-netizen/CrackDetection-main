import torch 
 
print("=== ПРОВЕРКА СИСТЕМЫ ===") 
print(f"PyTorch version: {torch.__version__}") 
 
if torch.cuda.is_available(): 
    print(f"✅ GPU доступен: {torch.cuda.get_device_name(0)}") 
    print(f"✅ Количество GPU: {torch.cuda.device_count()}") 
    for i in range(torch.cuda.device_count()): 
        print(f"✅ GPU {i}: {torch.cuda.get_device_name(i)}") 
else: 
    print("❌ GPU недоступен, будет использоваться CPU") 
 
input("Нажмите Enter для выхода...") 
