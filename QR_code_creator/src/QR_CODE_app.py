import qrcode
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageDraw, ImageTk


#FUNCTIONS

def onButtonConvert(*args):
    
    input = text_widget.get("1.0",tk.END).strip()
    
    if input: 
        #Create the image 
        qr.clear()
        qr.add_data(input)
        img = qr.make_image()
        resizedImg = img.resize((360,360))
        tkimage = ImageTk.PhotoImage(resizedImg)

        
        #Show it in the canvas 
        qrCanvas.delete("all")
        qrCanvas.create_image(0,0, anchor=tk.NW ,image=tkimage)
        qrCanvas.image=tkimage
        
        #Store the real image as an attribute to save it later on
        qrCanvas.qr_image = img
        
    else:
        #Inform the user that there is no data
        messagebox.showwarning("Error","First enter data please")
    
    
def onButtonSave(*args):
    
    # Access the image stored in the canvas
    if hasattr(qrCanvas, 'qr_image'):
        qr_image = qrCanvas.qr_image
        
        # Save the image to the specified file path
        file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                 filetypes=[("PNG files", "*.png"),
                                                            ("JPEG files", "*.jpg"),
                                                            ("All files", "*.*")])
        if file_path:
            qr_image.save(file_path)  # Save the image using PIL's save method
            messagebox.showinfo("Success", "Image saved")
    else:
        messagebox.showwarning("Error", "Generate the QR code before saving")
    



#APP


#Create the root window
root = tk.Tk()

#Set dimentions and title
root.title("QR CODE GENERATOR")
root.geometry("400x500")
root.config(bg="#72739c")
root.resizable(False,False)


frame1 = tk.Frame(root, bd=2, relief=tk.RAISED)
frame1.place(relx=0.5,x=-180, y=20, width=360, height=360)



qrCanvas = tk.Canvas(frame1, width=360, height=360)
qrCanvas.pack(fill=tk.BOTH)
#SOLVE IMAGE SIZE AND HOW TO INTERACT WIHT IT

frame2 = tk.Frame(root, bd=2, relief=tk.SUNKEN)
frame2.place(relx=0.5, x=-180, y=390, width=360, height=90)




text_widget = tk.Text(frame2, height=2, width=41, font=("Arial", 11))
text_widget.grid(row=0, column=0, padx=10, pady=5, columnspan=2, sticky="ew")  # Centered horizontally
text_widget.insert(tk.END, "Enter text")

# Convert Button
convertButton = tk.Button(frame2, width=10, text="Convert", command=onButtonConvert)
convertButton.grid(row=2, column=0, padx=5, pady=5)

# Save Button
saveButton = tk.Button(frame2, text="Save", command=onButtonSave)
saveButton.grid(row=2, column=1, padx=5, pady=5)


# Create an instance of QRCode
qr = qrcode.QRCode(
    version = 1,
    error_correction = qrcode.ERROR_CORRECT_H,
    box_size = 10,
    border = 4,
)

# Start the application
root.mainloop()