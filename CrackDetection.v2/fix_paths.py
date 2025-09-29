import os 
 
def get_project_root(): 
    return os.path.dirname(os.path.abspath(__file__)) 
 
print("=== ИСПРАВЛЕНИЕ ПУТЕЙ ДАННЫХ ===") 
 
project_root = get_project_root() 
data_yaml_path = os.path.join(project_root, 'dataset', 'data.yaml') 
 
print(f"📁 Корневая папка проекта: {project_root}") 
 
# Создаем универсальный data.yaml 
with open(data_yaml_path, 'w') as f: 
    f.write('# Dataset configuration\n') 
    f.write('path: .\n') 
    f.write('train: images/train\n') 
    f.write('val: images/val\n') 
    f.write('test: images/test\n') 
    f.write('\n') 
    f.write('# Number of classes\n') 
    f.write('nc: 1\n') 
    f.write('\n') 
    f.write('# Class names\n') 
    f.write('names: [\'crack\']\n') 
 
print(f"✅ data.yaml создан: {data_yaml_path}") 
print("✅ Пути исправлены для любого пользователя!") 
 
# Создаем необходимые папки 
folders = [ 
    'dataset/images/train', 
    'dataset/images/val', 
    'dataset/labels/train', 
    'dataset/labels/val', 
    'trained_models', 
    'test_images', 
    'detection_results', 
    'checked_images/with_cracks', 
    'checked_images/without_cracks' 
] 
 
for folder in folders: 
    full_path = os.path.join(project_root, folder) 
    os.makedirs(full_path, exist_ok=True) 
    print(f"✅ Создана папка: {folder}") 
 
print("\\n🎉 Система готова к работе!") 
print("💡 Добавьте изображения для обучения в dataset/images/train/") 
print("💡 Добавьте тестовые изображения в test_images/") 
input("Нажмите Enter для выхода...") 
