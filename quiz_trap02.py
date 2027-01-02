astr = "Hello Bob"

try:
    istr = int(astr)
    print("Converted:", istr)
except:  # noqa: E722
    istr = -1
    print("Caught bad input, default istr =", istr)