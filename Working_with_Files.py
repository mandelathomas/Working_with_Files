{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyPpxv/QrCZdf608jAj50AlY"
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Y1JVrmKJKWHb",
        "outputId": "dcecd4a1-480e-4c0f-9073-bd3496e44db2"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            " Enter Guess Name:  paul\n",
            "[' Paul James Pauline Castro  Mandela  Stephen Pauline waylee  Peterline  Tom James Peter Blessing Jameseta jayme Asatua Aronkollie Justin Bone Paula Peterline Timothy jose Mary']\n",
            "\n",
            "Subject: A little note from me to you\n",
            "\n",
            "Dear  Paul James Pauline Castro  Mandela  Stephen Pauline waylee  Peterline  Tom James Peter Blessing Jameseta jayme Asatua Aronkollie Justin Bone Paula Peterline Timothy jose Mary,\n",
            "\n",
            "I was just thinking about you and wanted to drop a line to say hello. It feels like it's been a while since we last properly caught up. \n",
            "How have things been on your end? I hope everything is going well with your new job, the family, and that project you were working on.\n",
            "\n",
            "Life here has been pretty good.  I've been spending a lot of time in the garden, I finally finished writing that book I told you about, and work has been busy but in a good way.\n",
            "\n",
            "I was reminiscing about that trip we took to the beach. It always makes me smile to think about the fun times we've had.\n",
            "\n",
            "Let's try to get together soon. Maybe we could grab coffee next week, go for a hike, or have a video call one evening.\n",
            "\n",
            "Thinking of you and sending my best.\n",
            "\n",
            "Warmly,\n",
            "\n",
            "Mandela Thomas\n",
            "\n",
            "    \n"
          ]
        }
      ],
      "source": [
        "\"\"\"\n",
        "Analyst Name : Mandela Philip Thomas\n",
        "Project Detail :  Working with Files and mail merge\n",
        "Date : Sept 15, 2025\n",
        "\"\"\"\n",
        "\n",
        "#create the file and add guess names to it\n",
        "\n",
        "with open('guess_list.txt', 'a') as guess_list:\n",
        "  guess_data_enter = input(str(\" Enter Guess Name: \"))\n",
        "  guess_names = guess_list.write(guess_data_enter)\n",
        "\n",
        "  #Read guess file data\n",
        "  with open('guess_list.txt', 'r') as guess_list:\n",
        "    guess_name = guess_list.readlines()\n",
        "    print(guess_name)\n",
        "\n",
        "\n",
        "#letter\n",
        "\n",
        "letter =    '''\n",
        "Subject: A little note from me to you\n",
        "\n",
        "Dear [Recipient's Name],\n",
        "\n",
        "I was just thinking about you and wanted to drop a line to say hello. It feels like it's been a while since we last properly caught up.\n",
        "How have things been on your end? I hope everything is going well with your new job, the family, and that project you were working on.\n",
        "\n",
        "Life here has been pretty good.  I've been spending a lot of time in the garden, I finally finished writing that book I told you about, and work has been busy but in a good way.\n",
        "\n",
        "I was reminiscing about that trip we took to the beach. It always makes me smile to think about the fun times we've had.\n",
        "\n",
        "Let's try to get together soon. Maybe we could grab coffee next week, go for a hike, or have a video call one evening.\n",
        "\n",
        "Thinking of you and sending my best.\n",
        "\n",
        "Warmly,\n",
        "\n",
        "Mandela Thomas\n",
        "\n",
        "    '''\n",
        "\n",
        " #write mail merge message to docx file\n",
        "\n",
        "with open('gess_letter.docx', 'w') as guess_letter:\n",
        "  for name in guess_name:\n",
        "    guess_letter.write(letter.replace('[Recipient\\'s Name]', name))\n",
        "    print(letter.replace('[Recipient\\'s Name]', name))\n"
      ]
    }
  ]
}