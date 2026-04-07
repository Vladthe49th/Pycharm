
homework_points = {
    "Python Web": 10,
    "ASP.NET Core": 11,
    "React": 10,
    "EF Core": 9,
    "SQL": -1000
}

for course, points in homework_points.items():
    print(f"{course} — {points} балів")


best_course = max(homework_points, key=homework_points.get)

print(f"\nНайвища оцінка з предмету: {best_course} — {homework_points[best_course]} балів")