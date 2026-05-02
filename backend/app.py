from project_app.__init__ import create_app

# הפונקציה create_app מייצרת את מופע ה-Flask
app = create_app()

if __name__ == '__main__':
    # מריצים את האפליקציה שיצרנו
    app.run(debug=True)