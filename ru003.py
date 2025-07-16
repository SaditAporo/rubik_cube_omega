import tkinter as tk

class CubeGUI:
    def __init__(self, master):
        self.master = master
        master.geometry("1400x800")
        
        # 各面の初期状態（6面、各面3x3のグリッド）
        self.faces = {
            "front": [["white"] * 3 for _ in range(3)],
            "back": [["yellow"] * 3 for _ in range(3)],
            "left": [["orange"] * 3 for _ in range(3)],
            "right": [["red"] * 3 for _ in range(3)],
            "top": [["blue"] * 3 for _ in range(3)],
            "bottom": [["green"] * 3 for _ in range(3)]
        }

        # 各面の中心に指定された色を設定
        self.faces["front"][1][1] = "white"
        self.faces["back"][1][1] = "yellow"
        self.faces["left"][1][1] = "orange"
        self.faces["right"][1][1] = "red"
        self.faces["top"][1][1] = "blue"
        self.faces["bottom"][1][1] = "green"

        # GUIに表示する面を初期化
        self.current_face = "front"

        # 左側の3D風のキャンバス
        self.canvas = tk.Canvas(master, width=300, height=300, bg="white")
        self.canvas.pack(side="left", padx=160, pady=40)

        # 右側の展開図用キャンバス
        self.canvas_right = tk.Canvas(master, width=800, height=600, bg="lightgray")
        self.canvas_right.pack(side="right", padx=40, pady=40)

        self.square_size_left = 100  # 各マスのサイズ
        self.square_size_right = 50
        self.draw_face(self.current_face)
        self.draw_unfolded_cube()

        # ボタンを作成（行と列ごとに）
        self.create_buttons()
    def create_buttons(self):
        # 行ボタン
        self.top_row_right_button = tk.Button(self.master, text="Top Row Right", command=lambda: self.rotate_row(0, 1))
        self.top_row_right_button.place(x=490, y=280)

        self.top_row_left_button = tk.Button(self.master, text="Top Row Left", command=lambda: self.rotate_row(0, -1))
        self.top_row_left_button.place(x=20, y=280)

        self.middle_row_right_button = tk.Button(self.master, text="Middle Row Right", command=lambda: self.rotate_row(1, 1))
        self.middle_row_right_button.place(x=490, y=380)

        self.middle_row_left_button = tk.Button(self.master, text="Middle Row Left", command=lambda: self.rotate_row(1, -1))
        self.middle_row_left_button.place(x=5, y=380)

        self.bottom_row_right_button = tk.Button(self.master, text="Bottom Row Right", command=lambda: self.rotate_row(2, 1))
        self.bottom_row_right_button.place(x=490, y=480)

        self.bottom_row_left_button = tk.Button(self.master, text="Bottom Row Left", command=lambda: self.rotate_row(2, -1))
        self.bottom_row_left_button.place(x=5, y=480)

        # 列ボタン
        self.left_col_up_button = tk.Button(self.master, text="Left Col Up", command=lambda: self.rotate_col(0, 1))
        self.left_col_up_button.place(x=160, y=200)

        self.left_col_down_button = tk.Button(self.master, text="Left Col Down", command=lambda: self.rotate_col(0, -1))
        self.left_col_down_button.place(x=150, y=570)

        self.middle_col_up_button = tk.Button(self.master, text="Middle Col Up", command=lambda: self.rotate_col(1, 1))
        self.middle_col_up_button.place(x=240, y=170)

        self.middle_col_down_button = tk.Button(self.master, text="Middle Col Down", command=lambda: self.rotate_col(1, -1))
        self.middle_col_down_button.place(x=240, y=600)

        self.right_col_up_button = tk.Button(self.master, text="Right Col Up", command=lambda: self.rotate_col(2, 1))
        self.right_col_up_button.place(x=350, y=200)

        self.right_col_down_button = tk.Button(self.master, text="Right Col Down", command=lambda: self.rotate_col(2, -1))
        self.right_col_down_button.place(x=350, y=570)

    def draw_face(self, face):
        self.canvas.delete("all")
        face_colors = self.faces[face]

        for i in range(3):
            for j in range(3):
                x1 = j * self.square_size_left
                y1 = i * self.square_size_left
                x2 = x1 + self.square_size_left
                y2 = y1 + self.square_size_left
                color = face_colors[i][j]
                self.canvas.create_rectangle(x1, y1, x2, y2, outline="black", fill=color)

    def draw_unfolded_cube(self):
        self.canvas_right.delete("all")
        positions = {
            "top": (4, 1),
            "left": (1, 4),
            "front": (4, 4),
            "right": (7, 4),
            "back": (10, 4),
            "bottom": (4, 7)
        }

        for face, (col_offset, row_offset) in positions.items():
            face_colors = self.faces[face]
            for i in range(3):
                for j in range(3):
                    x1 = (col_offset + j) * self.square_size_right
                    y1 = (row_offset + i) * self.square_size_right
                    x2 = x1 + self.square_size_right
                    y2 = y1 + self.square_size_right
                    color = face_colors[i][j]
                    self.canvas_right.create_rectangle(x1, y1, x2, y2, outline="black", fill=color)

    def rotate_row(self, row, direction):
        if row == 0:  # 上行を回転
            if direction == 1:  # 右回転
                temp = self.faces["front"][0][:]
                self.faces["front"][0] = self.faces["left"][0][:]
                self.faces["left"][0] = self.faces["back"][0][:]
                self.faces["back"][0] = self.faces["right"][0][:]
                self.faces["right"][0] = temp
                # top 面を90度回転
                self.faces["top"] = self.rotate_face(self.faces["top"], -1)
            else:  # 左回転
                temp = self.faces["front"][0][:]
                self.faces["front"][0] = self.faces["right"][0][:]
                self.faces["right"][0] = self.faces["back"][0][:]
                self.faces["back"][0] = self.faces["left"][0][:]
                self.faces["left"][0] = temp
                # top 面を90度逆回転
                self.faces["top"] = self.rotate_face(self.faces["top"], 1)
        elif row == 1:  # 中央行を回転
            if direction == 1:  # 右回転
                temp = self.faces["front"][1][:]
                self.faces["front"][1] = self.faces["left"][1][:]
                self.faces["left"][1] = self.faces["back"][1][:]
                self.faces["back"][1] = self.faces["right"][1][:]
                self.faces["right"][1] = temp
            else:  # 左回転
                temp = self.faces["front"][1][:]
                self.faces["front"][1] = self.faces["right"][1][:]
                self.faces["right"][1] = self.faces["back"][1][:]
                self.faces["back"][1] = self.faces["left"][1][:]
                self.faces["left"][1] = temp
        elif row == 2:  # 下行を回転
            if direction == 1:  # 右回転
                temp = self.faces["front"][2][:]
                self.faces["front"][2] = self.faces["left"][2][:]
                self.faces["left"][2] = self.faces["back"][2][:]
                self.faces["back"][2] = self.faces["right"][2][:]
                self.faces["right"][2] = temp
                # bottom 面を90度逆回転
                self.faces["bottom"] = self.rotate_face(self.faces["bottom"], -1)
            else:  # 左回転
                temp = self.faces["front"][2][:]
                self.faces["front"][2] = self.faces["right"][2][:]
                self.faces["right"][2] = self.faces["back"][2][:]
                self.faces["back"][2] = self.faces["left"][2][:]
                self.faces["left"][2] = temp
                # bottom 面を90度回転
                self.faces["bottom"] = self.rotate_face(self.faces["bottom"], 1)
        # 更新後に展開図も再描画
        self.draw_face(self.current_face)
        self.draw_unfolded_cube()

    def rotate_col(self, col, direction):
        temp = [None] *3
        if col == 0:  # 左列を回転
            if direction == 1:  # 上回転
                for i in range (3):
                    temp[i] = self.faces["front"][i][0]
                for i in range(3):
                    self.faces["front"][i][0] = self.faces["bottom"][i][0]
                for i in range(3):
                    self.faces["bottom"][i][0] = self.faces["back"][2-i][2]
                for i in range(3):
                    self.faces["back"][2-i][2] = self.faces["top"][i][0]
                for i in range(3):
                    self.faces["top"][i][0] = temp[i]
                # left 面を90度回転
                self.faces["left"] = self.rotate_face(self.faces["left"], -1)
            else:  # 下回転
                for i in range(3):
                    temp[i] = self.faces["front"][i][0]
                for i in range(3):
                    self.faces["front"][i][0] = self.faces["top"][i][0]
                for i in range(3):
                    self.faces["top"][i][0] = self.faces["back"][2-i][2]
                for i in range(3):
                    self.faces["back"][2-i][2] = self.faces["bottom"][i][0]
                for i in range(3):
                    self.faces["bottom"][i][0] = temp[i]
                # left 面を90度逆回転
                self.faces["left"] = self.rotate_face(self.faces["left"], 1) 
        elif col == 1:  # 中央列を回転
            if direction == 1:  # 上回転
                for i in range (3):
                    temp[i] = self.faces["front"][i][1]
                for i in range(3):
                    self.faces["front"][i][1] = self.faces["bottom"][i][1]
                for i in range(3):
                    self.faces["bottom"][i][1] = self.faces["back"][2-i][1]
                for i in range(3):
                    self.faces["back"][2-i][1] = self.faces["top"][i][1]
                for i in range(3):
                    self.faces["top"][i][1] = temp[i]
            else:  # 下回転
                for i in range(3):
                    temp[i] = self.faces["front"][i][1]
                for i in range(3):
                    self.faces["front"][i][1] = self.faces["top"][i][1]
                for i in range(3):
                    self.faces["top"][i][1] = self.faces["back"][2-i][1]
                for i in range(3):
                    self.faces["back"][2-i][1] = self.faces["bottom"][i][1]
                for i in range(3):
                    self.faces["bottom"][i][1] = temp[i]
        elif col == 2:  # 右列を回転
            if direction == 1:  # 上回転
                for i in range (3):
                    temp[i] = self.faces["front"][i][2]
                for i in range(3):
                    self.faces["front"][i][2] = self.faces["bottom"][i][2]
                for i in range(3):
                    self.faces["bottom"][i][2] = self.faces["back"][2-i][0]
                for i in range(3):
                    self.faces["back"][2-i][0] = self.faces["top"][i][2]
                for i in range(3):
                    self.faces["top"][i][2] = temp[i]
                # right 面を90度逆回転
                self.faces["right"] = self.rotate_face(self.faces["right"], 1)
            else:  # 下回転
                for i in range(3):
                    temp[i] = self.faces["front"][i][2]
                for i in range(3):
                    self.faces["front"][i][2] = self.faces["top"][i][2]
                for i in range(3):
                    self.faces["top"][i][2] = self.faces["back"][2-i][0]
                for i in range(3):
                    self.faces["back"][2-i][0] = self.faces["bottom"][i][2]
                for i in range(3):
                    self.faces["bottom"][i][2] = temp[i]
                # right 面を90度回転
                self.faces["right"] = self.rotate_face(self.faces["right"], -1)
        # 更新後に展開図も再描画
        self.draw_face(self.current_face)
        self.draw_unfolded_cube()
        
    def rotate_face(self, face, direction):
        if direction == 1:  # 時計回り
            return [
        [face[2][0], face[1][0], face[0][0]], 
        [face[2][1], face[1][1], face[0][1]], 
        [face[2][2], face[1][2], face[0][2]]   
    ]

        elif direction == -1:  # 反時計回り
            return [
        [face[0][2], face[1][2], face[2][2]], 
        [face[0][1], face[1][1], face[2][1]], 
        [face[0][0], face[1][0], face[2][0]]   
    ]

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Rubik Cube Cassiopeia")

    gui = CubeGUI(root)

    root.mainloop()