import requests
from bs4 import BeautifulSoup
import sys

def getHTML(url):
    header = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=header)
    return response.text

def parser(html):
    soup = BeautifulSoup(html, "html.parser")
    body = ""
    if soup.body:
        body = soup.body.get_text()

    cleanedBody = ""
    for char in body:
        if char.isalnum():
            cleanedBody += char
        else:
            cleanedBody += " "

    return cleanedBody.lower()

def frequency(cleanedBody):
    freq = {}
    words = cleanedBody.split()
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq

def hashWord(word):
    p = 53
    m = 2**64
    ans = 0
    power = 1
    for char in word:
        ans = (ans + ord(char) * power) % m
        power = (power * p) % m
    return ans

def sim_hash(freq):
    vector = [0] * 64

    for word, count in freq.items():
        h = hashWord(word)
        for i in range(64):
            bit = (h >> i) & 1
            if bit:
                vector[i] += count
            else:
                vector[i] -= count

    result = 0
    for i in range(64):
        if vector[i] > 0:
            result |= (1 << i)

    return result

def compare(url1, url2):
    html1 = getHTML(url1)
    html2 = getHTML(url2)

    cleanBody1 = parser(html1)
    cleanBody2 = parser(html2)

    freq1 = frequency(cleanBody1)
    freq2 = frequency(cleanBody2)

    sim1 = sim_hash(freq1)
    sim2 = sim_hash(freq2)

    xor = sim1 ^ sim2
    count = 0
    while xor:
        count += (xor & 1)
        xor >>= 1
    
    common_bits = 64 - count

    return common_bits

url1 = sys.argv[1]
url2 = sys.argv[2]

print(compare(url1, url2))