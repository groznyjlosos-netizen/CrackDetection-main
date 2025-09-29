import os 
import sys 
from ultralytics import YOLO 
import torch 
 
def get_project_root(): 
    # Автоматическое определение корневой папки проекта 
    return os.path.dirname(os.path.abspath(__file__)) 
 
def main(): 
    print("===============================") 
    print("   ОБУЧЕНИЕ МОДЕЛИ YOLOv8") 
    print("===============================") 
 
    # Автоматическое определение путей 
    project_root = get_project_root() 
    data_yaml_path = os.path.join(project_root, 'dataset', 'data.yaml') 
    dataset_path = os.path.join(project_root, 'dataset') 
 
    print(f"📁 Корневая папка проекта: {project_root}") 
    print(f"📄 Файл конфигурации: {data_yaml_path}") 
 
    # Проверка существования data.yaml 
    if not os.path.exists(data_yaml_path): 
        print("❌ ОШИБКА: data.yaml не найден!") 
        print("💡 Запустите 'Исправить пути данных' в главном меню") 
        input("Нажмите Enter чтобы выйти...") 
        return 
 
    # Проверка папок с данными 
    train_images_path = os.path.join(dataset_path, 'images', 'train') 
    val_images_path = os.path.join(dataset_path, 'images', 'val') 
 
    if not os.path.exists(train_images_path): 
        print("⚠️  Папка с тренировочными изображениями не найдена!") 
        print(f"💡 Создайте папку: {train_images_path}") 
 
    if not os.path.exists(val_images_path): 
        print("⚠️  Папка с валидационными изображениями не найдена!") 
        print(f"💡 Создайте папку: {val_images_path}") 
 
    # Проверка наличия изображений 
    train_images = [f for f in os.listdir(train_images_path) if f.endswith(('.jpg', '.png', '.jpeg'))] if os.path.exists(train_images_path) else [] 
 
    if len(train_images) == 0: 
        print("❌ ОШИБКА: Нет изображений для обучения!") 
        print(f"💡 Добавьте изображения в: {train_images_path}") 
        input("Нажмите Enter чтобы выйти...") 
        return 
 
    print(f"✅ Найдено тренировочных изображений: {len(train_images)}") 
 
    # Проверка GPU 
    if torch.cuda.is_available(): 
        device = 0 
        print(f"✅ Используется GPU: {torch.cuda.get_device_name(0)}") 
    else: 
        device = 'cpu' 
        print("⚠️  Используется CPU (обучение будет медленным)") 
 
    try: 
        # Загрузка модели YOLOv8n 
        print("📥 Загрузка модели YOLOv8n...") 
        model = YOLO('yolov8n.pt') 
 
        # Обучение модели 
        print("🚀 Начало обучения...") 
        results = model.train( 
            data=data_yaml_path, 
            epochs=20, 
            imgsz=416, 
            batch=32, 
            device=device, 
            workers=0, 
            patience=5, 
            lr0=0.01, 
            augment=True, 
            name='crack_detector', 
            exist_ok=True 
        ) 
 
        # Сохранение модели 
        models_dir = os.path.join(project_root, 'trained_models') 
        os.makedirs(models_dir, exist_ok=True) 
        model_path = os.path.join(models_dir, 'last_trained_model.pt') 
        model.save(model_path) 
        print(f"✅ Модель сохранена: {model_path}") 
 
    except Exception as e: 
        print(f"❌ ОШИБКА при обучении: {e}") 
        print("💡 Проверьте структуру данных и запустите 'Исправить пути'") 
 
    input("Нажмите Enter чтобы выйти...") 
 
if __name__ == '__main__': 
    main() 
