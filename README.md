
# Setup
Cada equipo debe hacer un fork desde este repo.

## Una unica vez
```commandline
git clone https://github.com/Alumno/BlaBlaTuring2627.git
cd blablacturing
git remote add upstream https://github.com/DavidHormigoRamirez/BlaBlaTuring2627.git
git remote -v    # origin = fork, upstream = repositorio del profesor
```

## Trabajo diario
```commandline
# 1. Sync main with upstream
git checkout main
git fetch upstream
git merge upstream/main          # or: git rebase upstream/main
git push origin main

# 2. Work on a feature branch (never directly on main)
git checkout -b vehicles/add-vehicle-model

# 3. Commit small and often
git add .
git commit -m "vehicles: add Vehicle model"

# 4. Before opening the PR, bring the branch up to date
git fetch upstream
git rebase upstream/main

# 5. Push to the fork and open a PR against upstream/main
git push origin vehicles/add-vehicle-model

```

## 🤝 Guía de Contribución 

Este proyecto sigue un flujo de trabajo colaborativo basado en **Forks** y **Pull Requests**, similar al de los proyectos reales de software libre.

> 📌 **Regla de oro:** Las tareas (*Issues*) están siempre en el repositorio principal del profesor (`DavidHormigoRamirez/BlaBlaTuring2627`), pero tú escribes el código en **tu propio Fork** (`origin`) y envías tus cambios mediante una **Pull Request**.

---

### 1️⃣ Configuración inicial (Solo se hace una vez)

Si aún no tienes el proyecto en tu ordenador:

1. Haz clic en el botón **Fork** (arriba a la derecha en el repositorio del profesor) para crear una copia en tu cuenta de GitHub.
2. Clona **tu fork** en tu equipo:
   ```bash
   git clone [https://github.com/TU_USUARIO_GITHUB/BlaBlaTuring2627.git](https://github.com/TU_USUARIO_GITHUB/BlaBlaTuring2627.git)
   cd BlaBlaTuring2627

```

3. Conecta tu repositorio local con el repositorio original del profesor llamándolo `upstream`:
```bash
git remote add upstream [https://github.com/DavidHormigoRamirez/BlaBlaTuring2627.git](https://github.com/DavidHormigoRamirez/BlaBlaTuring2627.git)

```


4. Comprueba que tienes ambos remotos configurados (`origin` = tu fork, `upstream` = repo de clase):
```bash
git remote -v

```



---

### 2️⃣ Antes de empezar cada tarea: Sincronizar cambios

Antes de tocar una sola línea de código, descarga los últimos avances que hayan subido otros grupos y que ya estén aceptados en el repositorio principal:

```bash
# 1. Descargar las novedades del repositorio principal
git fetch upstream

# 2. Cambiarte a tu rama main y fusionar los cambios
git checkout main
git merge upstream/main

# 3. Actualizar también tu fork en GitHub
git push origin main

```

---

### 3️⃣ Crear una rama para tu Issue

1. Ve a la pestaña **Issues** del repositorio principal y localiza la tarea asignada a tu grupo. Apunta su número (por ejemplo, `#2`).
2. Crea una rama nueva desde `main` con un nombre descriptivo que incluya el número de issue:
```bash
git checkout -b issue-2-vistas-viajes

```


*(⚠️ Nunca trabajes directamente sobre la rama `main`).*

---

### 4️⃣ Desarrollar, guardar cambios y subir a tu Fork

Mientras trabajas en tu aplicación de Django, ve guardando tus avances con *commits* claros:

```bash
git add .
git commit -m "Añade listado y vista de detalle privada de viajes"

```

Cuando termines la tarea y hayas comprobado que todo funciona sin errores en tu servidor local (`python manage.py runserver`), sube tu rama a **tu fork**:

```bash
git push -u origin issue-2-vistas-viajes

```

---

### 5️⃣ Entregar la tarea: Abrir la Pull Request

1. Entra en la página de **tu fork** en GitHub y pulsa el botón verde **"Compare & pull request"**.
2. Verifica las ramas en la parte superior:
* **base repository:** `DavidHormigoRamirez/BlaBlaTuring2627` | **base:** `main`
* **head repository:** `TU_USUARIO_GITHUB/BlaBlaTuring2627` | **compare:** `issue-2-vistas-viajes`


3. En la descripción de la Pull Request, escribe la palabra clave `Closes` seguida del número de tu issue (esto cerrará la tarea automáticamente cuando el profesor la apruebe):
```markdown
Closes #2

```


4. Revisa el *checklist* de la issue para asegurarte de que no te falta nada y pulsa **"Create pull request"**.

---

### 🆘 Solución rápida a problemas frecuentes

* **Me dice `fatal: remote upstream already exists`:** Significa que ya configuraste `upstream` antes. Salta directamente al paso 2.
* **Hay conflictos con las migraciones (`migrations/`):** Asegúrate de tocar únicamente los modelos y migraciones de **tu propia app**, nunca las de otros grupos.
* **Se me olvidó crear la rama y hice commits en `main`:** No pasa nada. Ejecuta `git checkout -b issue-X-nombre` antes de hacer `push`, y luego resetea tu `main` con `git checkout main && git reset --hard upstream/main`.
