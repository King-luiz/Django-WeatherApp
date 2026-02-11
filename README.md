Great work on this project, Lewins 👏
This is a very solid **Django + API integration** project for your portfolio and GitHub.

Below is a **professional, well-styled `README.md`** with smart icons and clear structure.

You can copy this directly into your project’s `README.md`.

---

# 🌦️ Global Weather Dashboard — Django Weather App

A modern weather web application built with **Django** that allows users to search for any country/city and instantly view detailed real-time weather information using the **OpenWeatherMap API**.

This project demonstrates:

* Django form handling
* API integration
* JSON data processing
* Dynamic template rendering
* Clean UI/UX design

---

## 🚀 Features

✅ Search for any country or city
✅ Displays real-time weather data
✅ Beautiful glassmorphism UI design
✅ Weather details include:

* 🌍 Country & Country Code
* 📍 Coordinates (Longitude, Latitude)
* 🌡️ Temperature in °C
* 💨 Pressure
* 💧 Humidity
* 🌤️ Weather status/description
* 🌇 Sunset time (converted from Unix timestamp)
* 🧭 Wind direction (converted from degrees to compass direction)
* ☀️ UV level estimation (based on cloud coverage — free API method)

---

## 🛠️ Technologies Used

| Technology         | Purpose           |
| ------------------ | ----------------- |
| 🐍 Python          | Backend logic     |
| 🌐 Django          | Web framework     |
| 🎨 HTML + CSS      | Frontend UI       |
| 🔗 OpenWeather API | Live weather data |
| 📦 JSON            | Data parsing      |

---

## 📸 UI Preview

> Modern glass effect dashboard with responsive weather cards and search bar.

---

## ⚙️ How It Works

1. User enters a country/city name.
2. Django captures the form data via POST.
3. The app calls the OpenWeather API.
4. JSON response is processed.
5. Data is formatted and sent to the template.
6. Weather cards update dynamically.

---

## 🔑 API Used

* OpenWeather Current Weather API

  ```
  https://api.openweathermap.org/data/2.5/weather
  ```

> ⚠️ Note: UV index is estimated because the official UV endpoint is paid.

---

## 🧠 Key Concepts Demonstrated

* Handling `MultiValueDictKeyError`
* Working with Django forms properly (`name` attribute)
* Converting Unix timestamps to readable time
* Converting wind degrees to compass directions
* Error debugging with external APIs
* Clean template logic using `{% if %}`

---

## ▶️ How to Run the Project

```bash
git clone <your-repo-link>
cd weatherApp
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py runserver
```

Open in browser:

```
http://127.0.0.1:8000/
```

---

## 📂 Project Structure

```
weatherApp/
│
├── templates/
│   └── index.html
│
├── views.py
├── urls.py
└── manage.py
```

---

## 💡 Future Improvements

* 🌤️ Add weather icons
* 🔄 Use AJAX (no page reload)
* 📱 Make PWA mobile version
* 🗺️ Add map view using coordinates
* 📊 Add 5-day forecast

---

## 👨‍💻 Author

**Lewins Mureithi Nderitu**
Full-Stack Web Developer & Designer

📧 Email: [mureithilewins@gmail.com](mailto:mureithilewins@gmail.com)
📞 Contact: +254 112876340
🔗 GitHub: [https://github.com/King-luiz](https://github.com/King-luiz)

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub and feel free to fork and improve it!




<img width="1287" height="691" alt="image" src="https://github.com/user-attachments/assets/34d3aa5d-ef61-421a-b7f7-9ce252fbaeb7" />


<img width="1318" height="697" alt="image" src="https://github.com/user-attachments/assets/d827083e-2d7b-4b07-b31c-9f7abf34ab15" />


<img width="1312" height="689" alt="image" src="https://github.com/user-attachments/assets/b9fc0634-f798-4f3f-ad50-26242058284e" />
