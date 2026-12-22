def convert_far_into_cel(far:float)->float:
    return (far - 32) * 5/9


if __name__ == "__main__":
    far = float(input("Enter input in farenheit: "))
    cel = convert_far_into_cel(far)
    print(f"Temperature in celcius is: {cel}")