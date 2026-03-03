import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_clown_face(face_color="yellow", eye_color="black", nose_color="red",
                    mouth_theta_start=200, mouth_theta_end=340, mouth_color="black"):
    """Draw a simple clown face using matplotlib."""
    fig, ax = plt.subplots()
    ax.add_patch(patches.Circle((0.5, 0.5), 0.4, color=face_color))

    ax.add_patch(patches.Circle((0.35, 0.65), 0.05, color=eye_color))
    ax.add_patch(patches.Circle((0.65, 0.65), 0.05, color=eye_color))

    ax.add_patch(patches.Circle((0.5, 0.5), 0.1, color=nose_color))

    ax.add_patch(
        patches.Arc((0.5, 0.35), 0.3, 0.15,
                    theta1=mouth_theta_start, theta2=mouth_theta_end,
                    color=mouth_color, lw=2)
    )

    ax.set_aspect("equal")
    ax.axis("off")
    plt.show()
    return {"status": "drawn", "tool": "draw_clown_face"}

def draw_tie(color="blue"):
    """Draw a simple necktie using matplotlib."""
    fig, ax = plt.subplots()
    ax.add_patch(patches.Polygon([[0.5, 0.9], [0.6, 0.7], [0.4, 0.7]], color=color))
    ax.add_patch(patches.Polygon([[0.4, 0.7], [0.6, 0.7], [0.5, 0.1]], color=color))

    ax.set_aspect("equal")
    ax.axis("off")
    plt.show()
    return {"status": "drawn", "tool": "draw_tie"}