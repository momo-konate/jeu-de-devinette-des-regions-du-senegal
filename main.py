import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. States Game")

image = "carte_senegal.gif"
screen.addshape(image)
turtle.shape(image)
screen.setup(width=700, height=550)

df = pd.read_csv("regions_senegal.csv")
all_states = df.region.to_list()
guessed_states = []

# Une seule tortue suffit pour écrire tous les noms
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

while len(guessed_states) < len(all_states):
    answer_user = screen.textinput(
        title=f"{len(guessed_states)}/{len(all_states)} États trouvés",
        prompt="Quel autre État connaissez-vous ? (Tapez 'Exit' pour quitter)"
    )

    # "Annuler" et "Exit" : on sauvegarde puis on quitte
    if answer_user is None or answer_user.strip().title() == "Exit":
        missing_states = [s for s in all_states if s not in guessed_states]
        pd.DataFrame({"regions": missing_states}).to_csv("regions_a_apprendre.csv", index=False)
        break

    answer_user = answer_user.strip().title()

    if answer_user in all_states and answer_user not in guessed_states:
        guessed_states.append(answer_user)
        state_data = df[df.region == answer_user]
        writer.goto(state_data.x.item(), state_data.y.item())
        writer.write(answer_user)

if len(guessed_states) == len(all_states):
    writer.goto(0, 290)
    writer.write("Bravo ! Les 14 regions sont trouvés.", align="center", font=("Arial", 18, "bold"))

# La fenêtre reste ouverte jusqu'à un clic
screen.mainloop()