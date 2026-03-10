from pyscript import Element

def compute_average(*args, **kwargs):
    try:
        # Get input values
        score1 = float(Element("score1").value)
        score2 = float(Element("score2").value)

        # Compute average
        average = (score1 + score2) / 2

        # Display average
        Element("average").element.innerText = f"{average:.2f}"

        # Determine pass/fail/almost
        if average >= 75:
            result_text = "Yes! You passed 🎉"
            result_color = "green"
        elif average >= 50:
            result_text = "Almost there 😅"
            result_color = "orange"
        else:
            result_text = "No, you failed 😢"
            result_color = "red"

        # Display result with color
        result_element = Element("result").element
        result_element.innerText = result_text
        result_element.style.color = result_color

        # Optionally, change average color too for fun
        avg_element = Element("average").element
        avg_element.style.color = result_color

    except ValueError:
        # Handle invalid input
        Element("average").element.innerText = "Invalid input!"
        Element("result").element.innerText = "—"
        Element("result").element.style.color = "#ff80b3"
        Element("average").element.style.color = "#7da8ff"