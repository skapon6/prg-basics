
def format(czas):
    r = []
    if "pm" in czas[1]:
        r.append(str(int(czas[0])+12))
        r.append(czas[1][:2])
        return r
    if "am" in czas[1]:
        r.append(str(int(czas[0])))
        r.append(czas[1][:2])
        return r
    return czas

def f(time1:str, time2:str):
    czas1 = time1.split(":")
    czas2 = time2.split(":")

    czas1_kopia = format(czas1)
    czas2_kopia = format(czas2)



    czas1_kopia = list(map(int, czas1_kopia))
    czas2_kopia = list(map(int, czas2_kopia))
    h1 = czas1_kopia[0]
    h2 =  czas2_kopia[0]

    m1 =  czas1_kopia[1]
    m2 = czas2_kopia[1]


    if h1 < h2:
        return time1
    if h2 < h1:
        return time2
    if h1 == h2:
        if m1 < m2:
            return time1
        if m2 < m1:
            return time2
    return time1





if __name__ == "__main__":
    print(f("13:06", "13:12"))
    print(f("1:38pm", "13:31"))
    print(f("08:08", "8:01am"))
    print(f("6:00pm","18:00"))