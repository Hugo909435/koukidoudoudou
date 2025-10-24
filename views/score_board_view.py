import arcade
import os



class ScoreboardView(arcade.View):
    
    def __init__(self):
        super().__init__()
        self.scores = []
        self.load_scores()
        
        self.background_sprite = arcade.Sprite("assets/backGround/space.png")
        self.background_list = arcade.SpriteList()
        self.background_list.append(self.background_sprite)
    
    def load_scores(self):
        self.scores = []
        
        if not os.path.exists("scores.txt"):
            return
        
        try:
            with open("scores.txt", "r") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        parts = line.split(",")
                        if len(parts) >= 3:
                            name = parts[0]
                            time_display = parts[1]
                            time_seconds = float(parts[2])
                            self.scores.append({
                                "name": name,
                                "time_display": time_display,
                                "time_seconds": time_seconds
                            })
            
            self.scores.sort(key=lambda x: x["time_seconds"])
            
        except Exception as e:
            print(f"Erreur lors du chargement des scores: {e}")
    
    def on_show_view(self):
        # Positionner le sprite au centre
        self.background_sprite.center_x = self.window.width // 2
        self.background_sprite.center_y = self.window.height // 2
        
        # Calculer l'échelle pour couvrir toute la fenêtre
        scale_x = self.window.width / self.background_sprite.width
        scale_y = self.window.height / self.background_sprite.height
        self.background_sprite.scale = max(scale_x, scale_y)
    
    def on_draw(self):
        self.clear()
        
        self.background_list.draw()
        
        arcade.draw_text(
            "🏆 CLASSEMENT 🏆",
            self.window.width // 2,
            self.window.height - 60,
            arcade.color.GOLD,
            font_size=40,
            anchor_x="center",
            bold=True
        )
        
        arcade.draw_text(
            "Les meilleurs temps pour atteindre le niveau 50",
            self.window.width // 2,
            self.window.height - 100,
            arcade.color.WHITE,
            font_size=16,
            anchor_x="center"
        )
        
        if not self.scores:
            arcade.draw_text(
                "Aucun score enregistré pour le moment",
                self.window.width // 2,
                self.window.height // 2,
                arcade.color.GRAY,
                font_size=20,
                anchor_x="center"
            )
        else:
            start_y = self.window.height - 170
            max_display = min(10, len(self.scores))
            
            for i in range(max_display):
                score = self.scores[i]
                y = start_y - (i * 50)
                
                if i == 0:
                    rank_color = arcade.color.GOLD
                    medal = "🥇"
                elif i == 1:
                    rank_color = arcade.color.SILVER
                    medal = "🥈"
                elif i == 2:
                    rank_color = arcade.color.BRONZE
                    medal = "🥉"
                else:
                    rank_color = arcade.color.WHITE
                    medal = f"{i+1}."
                
                arcade.draw_text(
                    medal,
                    self.window.width // 2 - 250,
                    y,
                    rank_color,
                    font_size=20,
                    anchor_x="left",
                    bold=True
                )
                
                arcade.draw_text(
                    score["name"],
                    self.window.width // 2 - 180,
                    y,
                    arcade.color.LIGHT_BLUE,
                    font_size=20,
                    anchor_x="left",
                    bold=True
                )
                
                arcade.draw_text(
                    score["time_display"],
                    self.window.width // 2 + 100,
                    y,
                    arcade.color.YELLOW,
                    font_size=20,
                    anchor_x="left",
                    bold=True
                )
        
    
    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            arcade.exit()
        
        elif key == arcade.key.R:
            from FarmerView import FarmerView
            game_view = FarmerView()
            self.window.show_view(game_view)