import arcade
import os
from core.farmer import Farmer
from core.ingredient import Ingredient


class FarmerView(arcade.View):
    
    def __init__(self):
        super().__init__()
        
        self.background_sprite = arcade.Sprite("assets/backGround/space.png")
        self.background_list = arcade.SpriteList()
        self.background_list.append(self.background_sprite)
        
        self.farmer = Farmer()
        
        self.passive_xp_timer = 0
        
        self.chrono = 0
        
        self.victory = False
        
        self.entering_name = False
        self.player_name = ""
        self.score_saved = False
        
        self.ble = Ingredient("blé", unlock_level=1)
        self.carotte = Ingredient("carotte", unlock_level=2)
        self.patate = Ingredient("patate", unlock_level=4)
        self.tomate = Ingredient("tomate", unlock_level=6)
        self.brocolis = Ingredient("brocolis", unlock_level=10)
        self.fraise = Ingredient("fraise", unlock_level=12)
        self.mais = Ingredient("maïs", unlock_level=14)
        self.coton = Ingredient("coton", unlock_level=16)
        self.ananas = Ingredient("ananas", unlock_level=18)
        
        self.farmer_sprite = arcade.Sprite("assets/farmer/Herve_without_background.png", scale=0.3)
        self.ble_sprite = arcade.Sprite("assets/ingredient/ble_without_background.png", scale=0.2)
        self.carotte_sprite = arcade.Sprite("assets/ingredient/carotte_without_background.png", scale=0.2)
        self.patate_sprite = arcade.Sprite("assets/ingredient/pattate_without_background.png", scale=0.2)
        self.tomate_sprite = arcade.Sprite("assets/ingredient/tomate_without_background.png", scale=0.2)
        self.ananas_sprite = arcade.Sprite("assets/ingredient/ananas_without_background.png", scale=0.2)
        self.brocolis_sprite = arcade.Sprite("assets/ingredient/brocolie_without_background.png", scale=0.2)
        self.fraise_sprite = arcade.Sprite("assets/ingredient/fraise_without_background.png", scale=0.2)
        self.mais_sprite = arcade.Sprite("assets/ingredient/mais_without_background.png", scale=0.2)
        self.coton_sprite = arcade.Sprite("assets/ingredient/coton_without_background.png", scale=0.2)
        
        self.farmer_list = arcade.SpriteList()
        self.ingredient_list = arcade.SpriteList()
        
        self.farmer_list.append(self.farmer_sprite)
        self.ingredient_list.append(self.ble_sprite)
        self.ingredient_list.append(self.carotte_sprite)
        self.ingredient_list.append(self.patate_sprite)
        self.ingredient_list.append(self.tomate_sprite)
        self.ingredient_list.append(self.ananas_sprite)
        self.ingredient_list.append(self.brocolis_sprite)
        self.ingredient_list.append(self.fraise_sprite)
        self.ingredient_list.append(self.mais_sprite)
        self.ingredient_list.append(self.coton_sprite)
        
        self.ingredients = [
            (self.ble, self.ble_sprite, "A", "blé"),
            (self.carotte, self.carotte_sprite, "Z", "carotte"),
            (self.patate, self.patate_sprite, "E", "patate"),
            (self.tomate, self.tomate_sprite, "R", "tomate"),
            (self.ananas, self.ananas_sprite, "T", "ananas"),
            (self.brocolis, self.brocolis_sprite, "Y", "brocolis"),
            (self.fraise, self.fraise_sprite, "U", "fraise"),
            (self.mais, self.mais_sprite, "I", "maïs"),
            (self.coton, self.coton_sprite, "O", "coton")
        ]
    
    def on_show_view(self):
        self.background_sprite.center_x = self.window.width // 2
        self.background_sprite.center_y = self.window.height // 2
        
        scale_x = self.window.width / self.background_sprite.width
        scale_y = self.window.height / self.background_sprite.height
        self.background_sprite.scale = max(scale_x, scale_y)
    
    def save_score(self, name, time):
        try:
            if not os.path.exists("scores.txt"):
                with open("scores.txt", "w") as f:
                    f.write("")
            
            with open("scores.txt", "a") as f:
                minutes = int(time // 60)
                secondes = int(time % 60)
                f.write(f"{name},{minutes:02d}:{secondes:02d},{time:.2f}\n")
            
            print(f"Score sauvegardé: {name} - {minutes:02d}:{secondes:02d}")
        except Exception as e:
            print(f"Erreur lors de la sauvegarde du score: {e}")
    
    def on_draw(self):
        self.clear()
    
        self.background_list.draw()
        
        if self.victory:
            arcade.draw_text(
                " VICTOIRE ! ",
                self.window.width // 2,
                self.window.height // 2 + 100,
                arcade.color.GOLD,
                font_size=50,
                anchor_x="center",
                bold=True
            )
            arcade.draw_text(
                "Vous avez atteint le niveau 20 !",
                self.window.width // 2,
                self.window.height // 2 + 30,
                arcade.color.WHITE,
                font_size=25,
                anchor_x="center"
            )
            
            minutes = int(self.chrono // 60)
            secondes = int(self.chrono % 60)
            arcade.draw_text(
                f"Temps: {minutes:02d}:{secondes:02d}",
                self.window.width // 2,
                self.window.height // 2 - 20,
                arcade.color.YELLOW,
                font_size=22,
                anchor_x="center",
                bold=True
            )
            
            if self.entering_name:
                arcade.draw_text(
                    "Entrez votre prénom:",
                    self.window.width // 2,
                    self.window.height // 2 - 80,
                    arcade.color.LIGHT_BLUE,
                    font_size=20,
                    anchor_x="center"
                )
                
                display_name = self.player_name + "_"
                arcade.draw_text(
                    display_name,
                    self.window.width // 2,
                    self.window.height // 2 - 120,
                    arcade.color.WHITE,
                    font_size=24,
                    anchor_x="center",
                    bold=True
                )
                
                arcade.draw_text(
                    "Appuyez sur ENTRÉE pour valider",
                    self.window.width // 2,
                    self.window.height // 2 - 160,
                    arcade.color.GRAY,
                    font_size=14,
                    anchor_x="center"
                )
            elif self.score_saved:
                arcade.draw_text(
                    "Score enregistré !",
                    self.window.width // 2,
                    self.window.height // 2 - 80,
                    arcade.color.LIGHT_GREEN,
                    font_size=20,
                    anchor_x="center"
                )
                arcade.draw_text(
                    "Appuyez sur S pour voir le classement",
                    self.window.width // 2,
                    self.window.height // 2 - 120,
                    arcade.color.YELLOW,
                    font_size=16,
                    anchor_x="center"
                )
            else:
                arcade.draw_text(
                    "Bravo, maître fermier !",
                    self.window.width // 2,
                    self.window.height // 2 - 80,
                    arcade.color.LIGHT_GREEN,
                    font_size=20,
                    anchor_x="center"
                )
                arcade.draw_text(
                    "Appuyez sur ENTRÉE pour enregistrer votre score",
                    self.window.width // 2,
                    self.window.height // 2 - 120,
                    arcade.color.YELLOW,
                    font_size=16,
                    anchor_x="center"
                )
            
            return
        
        arcade.draw_text(
            self.farmer.get_info(),
            self.window.width // 2,
            self.window.height - 40,
            arcade.color.WHITE,
            font_size=18,
            anchor_x="center",
            bold=True
        )
        
        minutes = int(self.chrono // 60)
        secondes = int(self.chrono % 60)
        arcade.draw_text(
            f"⏱️ {minutes:02d}:{secondes:02d}",
            20,
            self.window.height - 40,
            arcade.color.YELLOW,
            font_size=18,
            bold=True
        )
        
        cols = 3
        rows = 3
        
        margin_x = 120
        margin_y = 100
        available_width = self.window.width - (2 * margin_x)
        available_height = self.window.height - 150 - margin_y
        
        spacing_x = available_width // (cols - 1) if cols > 1 else 0
        spacing_y = available_height // (rows - 1) if rows > 1 else 0
        
        start_x = margin_x
        start_y = self.window.height - 120
        
        for i, (ingredient, sprite, key, name) in enumerate(self.ingredients):
            col = i % cols
            row = i // cols
            x = start_x + (spacing_x * col)
            y = start_y - (spacing_y * row)
            
            self.draw_ingredient(ingredient, sprite, x, y, key)
        
        self.ingredient_list.draw()
    
    def draw_ingredient(self, ingredient, sprite, x, y, key):
        sprite.center_x = x
        sprite.center_y = y
        
        unlocked = ingredient.is_unlocked(self.farmer.level)
        
        if not unlocked:
            sprite.alpha = 40   
        elif ingredient.available:
            sprite.alpha = 255
        else:
            sprite.alpha = 80
        
        arcade.draw_text(
            ingredient.type.upper(),
            x,
            y + 50,
            arcade.color.WHITE,
            font_size=13,
            anchor_x="center",
            bold=True
        )
        
        arcade.draw_text(
            f"[{key}]",
            x,
            y - 50,
            arcade.color.YELLOW,
            font_size=14,
            anchor_x="center",
            bold=True
        )
        
        if not unlocked:
            status = f"🔒 Niv.{ingredient.unlock_level}"
            status_color = arcade.color.GRAY
        elif ingredient.available:
            status = f"+{ingredient.xp} XP"
            status_color = arcade.color.LIGHT_GREEN
        else:
            status = f"{int(ingredient.timer)}s"
            status_color = arcade.color.RED
        
        arcade.draw_text(
            status,
            x,
            y - 70,
            status_color,
            font_size=12,
            anchor_x="center",
            bold=True
        )
    
    def on_key_press(self, key, modifiers):
        if self.victory and self.entering_name:
            if key == arcade.key.RETURN or key == arcade.key.ENTER:
                if self.player_name.strip():
                    self.save_score(self.player_name.strip(), self.chrono)
                    self.entering_name = False
                    self.score_saved = True
                else:
                    self.save_score("Anonyme", self.chrono)
                    self.entering_name = False
                    self.score_saved = True
            elif key == arcade.key.BACKSPACE:
                self.player_name = self.player_name[:-1]
            return
        
        if self.victory and not self.score_saved:
            if key == arcade.key.RETURN or key == arcade.key.ENTER:
                self.entering_name = True
                return
        
        if self.victory and self.score_saved:
            if key == arcade.key.S:
                from views.score_board_view import ScoreboardView
                scoreboard = ScoreboardView()
                self.window.show_view(scoreboard)
                return
        
        key_mapping = {
            arcade.key.A: self.ble,
            arcade.key.Z: self.carotte,
            arcade.key.E: self.patate,
            arcade.key.R: self.tomate,
            arcade.key.T: self.ananas,
            arcade.key.Y: self.brocolis,
            arcade.key.U: self.fraise,
            arcade.key.I: self.mais,
            arcade.key.O: self.coton
        }
        
        if key in key_mapping:
            ingredient = key_mapping[key]
            xp = ingredient.harvest(self.farmer.level)
            if xp > 0:
                self.farmer.add_xp(xp)
            elif not ingredient.is_unlocked(self.farmer.level):
                print(f"{ingredient.type.upper()} verrouillé ! Atteignez le niveau {ingredient.unlock_level} pour le débloquer.")
    
    def on_text(self, text):
        if self.victory and self.entering_name:

            if len(self.player_name) < 20 and text.isprintable():
                self.player_name += text
    
    def on_update(self, delta_time):
        if self.victory:
            return
        
        
        self.chrono += delta_time
        
        if self.farmer.level >= 20:
            self.victory = True
            minutes = int(self.chrono // 60)
            secondes = int(self.chrono % 60)
            print(f"Niveau 20 atteint en {minutes:02d}:{secondes:02d} !")
            return
        
        self.passive_xp_timer += delta_time
        if self.passive_xp_timer >= 1.0:
            self.farmer.add_xp(1)
            self.passive_xp_timer -= 1.0
        
        for ingredient, _, _, _ in self.ingredients:
            ingredient.update(delta_time)