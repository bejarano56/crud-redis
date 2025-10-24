from views.menu_view import MenuView

if __name__ == "__main__":
    print(" Conectando a Redis...")
    menu = MenuView()
    menu.mostrar_menu()
