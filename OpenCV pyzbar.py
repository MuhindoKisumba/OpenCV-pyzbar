import cv2
from pyzbar.pyzbar import decode

# Ouvrir la webcam (0 = caméra par défaut)
cap = cv2.VideoCapture(0)

print("Appuie sur 'q' pour quitter")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Détecter et décoder les codes-barres
    barcodes = decode(frame)

    for barcode in barcodes:
        # Récupérer les données du code-barres
        barcode_data = barcode.data.decode("utf-8")
        barcode_type = barcode.type

        # Dessiner un rectangle autour du code-barres
        x, y, w, h = barcode.rect
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Afficher le texte
        text = f"{barcode_data} ({barcode_type})"
        cv2.putText(frame, text, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        print(f"Code détecté : {barcode_data} | Type : {barcode_type}")

    # Afficher la vidéo
    cv2.imshow("Scanner de code-barres", frame)

    # Quitter avec la touche 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Libérer les ressources
cap.release()
cv2.destroyAllWindows()