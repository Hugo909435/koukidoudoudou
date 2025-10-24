import arcade
from views.farmer_view import FarmerView


class MenuView(arcade.View):
    def on_show(self):
        arcade.set_background_color(arcade.color.DARK_BLUE_GRAY)
    
    def on_draw(self):
        self.clear()
        arcade.draw_text(
            "Koukidou Doudou", 
            self.window.width/2, 
            self.window.height/2 + 50, 
            arcade.color.WHITE, 
            40, 
            anchor_x="center"
        )
        arcade.draw_text(
            "Appuyez sur ESPACE pour commencer à cooker", 
            self.window.width/2, 
            self.window.height/2, 
            arcade.color.LIGHT_GRAY, 
            20, 
            anchor_x="center"
        )
    
    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            farmer_view = FarmerView()
            self.window.show_view(farmer_view)