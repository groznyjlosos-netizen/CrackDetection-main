import os 
from ultralytics import YOLO 
import glob 
import shutil
import cv2
import numpy as np

def detect_cracks_on_images(): 
    print("=== ДЕТЕКЦИЯ ТРЕЩИН НА ИЗОБРАЖЕНИЯХ ===") 

    # Путь к последней обученной модели
    model_path = 'trained_models/last_trained_model.pt'

    if not os.path.exists(model_path): 
        print("ERROR: Обученная модель не найдена!") 
        print(f"INFO: Ожидаемый путь: {model_path}") 
        print("INFO: Запустите обучение: train_model.bat") 
        input("Нажмите Enter чтобы выйти...") 
        return 

    try: 
        model = YOLO(model_path) 
        print(f"✅ Модель загружена: {model_path}") 
    except Exception as e: 
        print(f"ERROR: Ошибка загрузки модели: {e}") 
        input("Нажмите Enter чтобы выйти...") 
        return 

    # Ищем изображения 
    test_images = 'test_images/*.jpg' 
    images = glob.glob(test_images) 
    if not images: 
        print("ERROR: Изображения не найдены!") 
        print("INFO: Положите тестовые изображения в папку test_images/") 
        input("Нажмите Enter чтобы выйти...") 
        return 

    print(f"INFO: Найдено изображений: {len(images)}") 

    # Создаем папки для результатов 
    os.makedirs('detection_results', exist_ok=True)
    os.makedirs('checked_images', exist_ok=True)
    os.makedirs('checked_images/with_cracks', exist_ok=True)
    os.makedirs('checked_images/without_cracks', exist_ok=True)
    os.makedirs('debug_detections', exist_ok=True)  # Для отладки

    # Настройки детекции
    confidence_threshold = 0.25  # Минимальная уверенность для детекции
    
    total_detections = 0
    
    # Обработка изображений 
    for i, image_path in enumerate(images, 1): 
        print(f"\nPROCESS: Обрабатываю {i}/{len(images)}: {os.path.basename(image_path)}") 

        try: 
            # Детекция с пониженным порогом уверенности
            results = model.predict(
                source=image_path,
                conf=confidence_threshold,
                save=False,  # Не сохранять автоматически
                imgsz=416
            )

            image_cracks_found = False
            cracks_count = 0
            
            for r in results:
                # Сохраняем результат с bounding boxes
                output_path = f'detection_results/result_{os.path.basename(image_path)}'
                
                # Рисуем результаты с более заметными bounding boxes
                plotted = r.plot(
                    line_width=2,  # Более толстые линии
                    font_size=1.0,  # Более крупный текст
                    conf=True  # Показывать уверенность
                )
                
                # Сохраняем изображение с детекциями
                cv2.imwrite(output_path, plotted)
                
                # Анализируем bounding boxes
                if len(r.boxes) > 0:
                    image_cracks_found = True
                    cracks_count = len(r.boxes)
                    
                    print(f"✅ Найдено трещин: {cracks_count}") 
                    for j, box in enumerate(r.boxes, 1): 
                        confidence = float(box.conf[0])
                        coords = box.xyxy[0].cpu().numpy()  # Координаты bounding box
                        print(f"   Трещина {j}: уверенность {confidence:.3f}")
                        print(f"   Координаты: {coords}")
                        
                    total_detections += cracks_count
                    
                    # Копируем оригинальное изображение в папку с найденными трещинами
                    dest_path = f'checked_images/with_cracks/{os.path.basename(image_path)}'
                    shutil.copy2(image_path, dest_path)
                    print(f"📁 Изображение сохранено в: {dest_path}")
                    
                    # Сохраняем отладочную информацию
                    debug_path = f'debug_detections/debug_{os.path.basename(image_path)}'
                    cv2.imwrite(debug_path, plotted)
                    
                else: 
                    print("❌ Трещин не обнаружено")
                    # Копируем оригинальное изображение в папку без трещин
                    dest_path = f'checked_images/without_cracks/{os.path.basename(image_path)}'
                    shutil.copy2(image_path, dest_path)
                    print(f"📁 Изображение сохранено в: {dest_path}")

        except Exception as e: 
            print(f"ERROR: Ошибка при обработке {image_path}: {e}") 

    # Статистика
    with_cracks_count = len(os.listdir('checked_images/with_cracks'))
    without_cracks_count = len(os.listdir('checked_images/without_cracks'))
    
    print(f"\n📊 СТАТИСТИКА ОБРАБОТКИ:")
    print(f"✅ Изображений с трещинами: {with_cracks_count}")
    print(f"❌ Изображений без трещин: {without_cracks_count}")
    print(f"🔍 Всего обнаружено трещин: {total_detections}")
    print(f"📂 Результаты детекции: папка 'detection_results'")
    print(f"📂 Проверенные изображения: папка 'checked_images'")
    print(f"🐛 Отладочная информация: папка 'debug_detections'")
    
    if total_detections == 0:
        print(f"\n⚠️  ВНИМАНИЕ: Трещины не обнаружены на всех изображениях!")
        print("Возможные причины:")
        print("1. Модель недостаточно обучена")
        print("2. Трещины слишком мелкие или нечеткие")
        print("3. Порог уверенности слишком высокий")
        print("4. Изображения отличаются от тренировочных")
    
    input("Нажмите Enter чтобы выйти...") 

if __name__ == "__main__":  
    detect_cracks_on_images()