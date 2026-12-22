def convert_cel_into_far(cel:float)->float:
    return (cel * 9/5) + 32

if __name__ == "__main__":
    cel = float(input("Enter input in celcius: "))
    far = convert_cel_into_far(cel)
    print(f"Temperature in farenheit is: {far}")