import tkinter as tk
from tkinter import ttk
from model.create_password import create_password as crp
from model.password_manager import PasswordManager

def password_gui(source="./src/passwords.json"):

    def init_app(root):

        root.title("Gestionnaire de mots de passe")
        root.geometry("750x750")
        root.minsize(750,750)
        root.configure(bg="#93123D")

        title_frame = tk.Frame(root, bg="#eac4d2")
        title_frame.pack(fill=tk.X, side=tk.TOP, padx=20, pady=20)
        accounts_title = tk.Label(title_frame, text="Liste des comptes", bg="#eac4d2", fg="#93123D", font=("Courrier", 30))
        accounts_title.pack(expand=True, fill="both", pady=20)

        container = tk.Frame(root, bg="#93123D")
        container.pack(anchor=tk.N, fill=tk.X, pady=20, padx=20)

        new_account_button = tk.Button(root, text="Nouveau compte", bg="#eac4d2", fg="#93123D", font=("Courrier", 20), command=lambda: new_account(container))
        new_account_button.pack(side=tk.BOTTOM, pady=30)

        return container

    def clear_container(container):
        for widget in container.winfo_children():
            widget.destroy()

    def create_acc_list(container) :
        passwords = PasswordManager(source)
        clear_container(container)

        canvas_height = 450
        accounts_canvas = tk.Canvas(
            container,
            bg="#93123D",
            highlightbackground="#eac4d2",
            highlightthickness=1,
            height=canvas_height
        )
        accounts_canvas.pack(side=tk.LEFT, fill=tk.X, expand=True)

        scrollbar = ttk.Scrollbar(container, orient="vertical", command=accounts_canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        accounts_canvas.configure(yscrollcommand=scrollbar.set)


        inner_frame = tk.Frame(accounts_canvas, bg="black")
        window_id = accounts_canvas.create_window((0, 0), window=inner_frame, anchor="nw")

        def on_inner_frame_configure(event):
            accounts_canvas.configure(scrollregion=accounts_canvas.bbox("all"))

        def on_canvas_configure(event):
            canvas_width = event.width
            accounts_canvas.itemconfig(window_id, width=canvas_width)

        inner_frame.bind("<Configure>", on_inner_frame_configure)
        accounts_canvas.bind("<Configure>", on_canvas_configure)

        def _on_mousewheel(event):
            if event.num == 4:  # Linux scroll up
                accounts_canvas.yview_scroll(-1, "units")
            elif event.num == 5:  # Linux scroll down
                accounts_canvas.yview_scroll(1, "units")
            else:
                # Windows/Mac
                accounts_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

            # Bind global (quand la souris est sur le canvas)

        accounts_canvas.bind_all("<MouseWheel>", _on_mousewheel)  # Windows/Mac
        accounts_canvas.bind_all("<Button-4>", _on_mousewheel)  # Linux
        accounts_canvas.bind_all("<Button-5>", _on_mousewheel)

        for account in passwords.passwords.keys():
            account_line = tk.Frame(
                inner_frame,
                bg="#93123D",
                highlightbackground="#eac4d2",
                highlightthickness=2
            )
            account_name = tk.Label(
                account_line,
                text=account,
                bg="#93123D",
                fg="#eac4d2",
                font=("Courier", 20)  # "Courier" plutôt que "Courrier" (nom de police standard)
            )
            account_button = tk.Button(
                account_line,
                text="Detail",
                bg="#eac4d2",
                fg="#93123D",
                font=("Courier", 20),
                command=lambda acc=account: account_info(container, acc)
            )
            account_name.pack(side=tk.LEFT, fill=tk.Y, pady=10, padx=10)
            account_button.pack(side=tk.RIGHT, fill=tk.Y, pady=20, padx=25)
            account_line.pack(side=tk.TOP, fill=tk.X)

        return accounts_canvas

    def account_info(container, account):
        passwords = PasswordManager(source)
        clear_container(container)
        passwd = passwords.get_password(account)

        canvas_height = 450

        info_canvas = tk.Canvas(
            container,
            bg="#93123D",
            highlightthickness=0
        )
        info_canvas.pack(side=tk.LEFT, fill=tk.X, expand=True)

        name_line = tk.Frame(
            info_canvas,
            bg="#93123D",
            highlightbackground="#eac4d2",
            highlightthickness=2
        )
        name_line.pack(side=tk.TOP, fill=tk.X, pady=30)
        password_line=tk.Frame(
            info_canvas,
            bg="#93123D",
            highlightbackground="#eac4d2",
            highlightthickness=2
        )
        password_line.pack(side=tk.TOP, fill=tk.X, pady=30)

        account_name_label = tk.Label(name_line, text="nom du compte:", fg="#eac4d2", bg="#93123D", font=("Courier", 20))
        account_name_label.pack(side=tk.LEFT, fill=tk.X, padx=10)
        account_name = tk.Label(name_line, text = account, fg="#eac4d2", bg="#93123D",font=("Courier", 25))
        account_password_label = tk.Label(password_line, text = "mot de passe", fg="#eac4d2", bg="#93123D", font=("Courier", 20))
        account_password_label.pack(side=tk.LEFT, fill=tk.X, padx=10)
        account_password = tk.Label(password_line, text = passwd, fg="#eac4d2", bg="#93123D", font=("Courier", 25))
        account_name.pack(side=tk.RIGHT, fill=tk.Y, pady=10, padx=10)
        account_password.pack(side=tk.RIGHT, pady=10, padx=10)

        button_line = tk.Frame(
            info_canvas,
            bg="#93123D"
        )
        button_line.pack(side=tk.BOTTOM, fill=tk.X, pady=50)
        return_button = tk.Button(
            button_line,
            text="Retour",
            bg="#eac4d2",
            fg="#93123D",
            font=("Courier", 20),
            command=lambda: create_acc_list(container)
        )
        return_button.pack(side=tk.LEFT, padx=25)

        modify_button = tk.Button(
            button_line,
            text="Changer MDP",
            bg="#eac4d2",
            fg="#93123D",
            font=("Courier", 20),
            command=lambda: modify_password(container, account)
        )
        modify_button.pack(side=tk.RIGHT, padx=25)

        del_button = tk.Button(
            button_line,
            text="Supprimer",
            bg="#eac4d2",
            fg="#93123D",
            font=("Courier", 20),
            command=lambda: delete_account(container, account)
        )
        del_button.pack(side=tk.RIGHT, padx=25)

    def delete_account(container, account):
        passwords = PasswordManager(source)
        passwords.del_account(account)
        create_acc_list(container)

    def modify_password(container, account):
        passwords = PasswordManager(source)
        new_password = crp()
        passwords.change_password(account, new_password)
        account_info(container, account)

    def new_account(container):
        passwords = PasswordManager(source)
        clear_container(container)

        field_frame = tk.Frame(container, bg="#93123D")
        field_frame.pack(side=tk.TOP, fill=tk.X, pady=85)

        account_label = tk.Label(field_frame, text="Nom du compte", fg="#eac4d2", bg="#93123D", font=("Courier", 20))
        account_label.pack(side=tk.TOP, fill=tk.X, pady=20)
        account_name = tk.Entry(field_frame, font=("Courier", 25))
        account_name.pack(side=tk.TOP, fill=tk.X, pady=20, padx=40)
        def create_account():
            if account_name.get() != "" and account_name.get() != "Nom du compte invalide" and not passwords.check_account(account_name.get()):
                new_password = crp()
                passwords.create_account(account_name.get(), new_password)
                account_info(container, account_name.get())
            else:
                account_name.delete(0, tk.END)
                account_name.insert(0, "Nom du compte invalide")

        return_button = tk.Button(
            field_frame,
            text="Retour",
            bg="#eac4d2",
            fg="#93123D",
            font=("Courier", 20),
            command=lambda: create_acc_list(container)
        )
        return_button.pack(side=tk.LEFT, padx=25)

        submit_button = tk.Button(
            field_frame,
            text="Créer",
            bg="#eac4d2",
            fg="#93123D",
            font=("Courier", 20),
            command=create_account
        )
        submit_button.pack(side=tk.RIGHT, padx=25, pady=50)
    # passwords = PasswordManager(source)
    #
    #
    #
    #
    #
    # accounts_canva = tk.Canvas(root, bg="#eac4d2", highlightbackground="#eac4d2", highlightthickness=2, height=500)
    # for account in passwords.passwords.keys():
    #     account_line = tk.Frame(accounts_canva, bg="#93123D", highlightbackground="#eac4d2", highlightthickness=2)
    #     account_name = tk.Label(account_line, text=account, bg="#93123D", fg="#eac4d2", font=("Courrier", 20))
    #     account_button = tk.Button(account_line, text="Detail", bg="#eac4d2", fg="#93123D", font=("Courrier", 20))
    #     account_name.pack(side=tk.LEFT, fill=tk.Y, pady=10, padx=10)
    #     account_button.pack(side=tk.RIGHT, fill=tk.Y, pady=20, padx=25)
    #     account_line.pack(side=tk.TOP, fill=tk.X)
    # accounts_canva.pack(anchor=tk.N, fill=tk.X, pady=20, padx=20)
    #
    root = tk.Tk()
    main_container = init_app(root)
    create_acc_list(main_container)
    root.mainloop()

password_gui()




