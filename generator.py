{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMJDiHN9AcaFMru8591vIw2",
      "include_colab_link": true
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
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/manlikegoose/-plp-da-a7-pesapap-growth-analytics/blob/main/generator.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 7,
      "metadata": {
        "id": "sTg7LMuS-wC7"
      },
      "outputs": [],
      "source": [
        "import pandas as pd\n",
        "import numpy as np\n",
        "\n"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# user dataframe\n",
        "rng = np.random.default_rng(77)\n",
        "\n",
        "users = pd.DataFrame({\n",
        "\n",
        "    \"user_id\": range(1, 3001),\n",
        "\n",
        "    \"signup_date\": (pd.to_datetime(\"2026-01-01\")\n",
        "\n",
        "                    + pd.to_timedelta(rng.integers(0, 120, 3000), unit=\"D\"))\n",
        "\n",
        "                   .strftime(\"%Y-%m-%d\"),\n",
        "\n",
        "    \"county\": rng.choice([\"Nairobi\", \"Mombasa\", \"Kisumu\", \"Nakuru\", \"Eldoret\"], 3000),\n",
        "\n",
        "    \"acquisition_channel\": rng.choice([\"Referral\", \"Social\", \"Agent\", \"Search\"],\n",
        "\n",
        "                                      3000),\n",
        "\n",
        "})\n",
        "\n",
        "m = 12000\n",
        "users.to_csv(\"users.csv\", index=False)\n"
      ],
      "metadata": {
        "id": "LJbg63t6_olm"
      },
      "execution_count": 8,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "#transaction data frame\n",
        "txns = pd.DataFrame({\n",
        "\n",
        "    \"txn_id\": range(1, m + 1),\n",
        "\n",
        "    \"user_id\": rng.integers(1, 3001, m),\n",
        "\n",
        "    \"txn_date\": (pd.to_datetime(\"2026-01-15\")\n",
        "\n",
        "                 + pd.to_timedelta(rng.integers(0, 150, m), unit=\"D\"))\n",
        "\n",
        "                .strftime(\"%Y-%m-%d\"),\n",
        "\n",
        "    \"product\": rng.choice([\"Airtime\", \"Bill Pay\", \"Send Money\", \"Merchant Pay\"], m,\n",
        "\n",
        "                          p=[0.3, 0.2, 0.35, 0.15]),\n",
        "\n",
        "    \"amount\": rng.lognormal(6.8, 0.9, m).round(0),\n",
        "\n",
        "})\n",
        "\n",
        "\n",
        "txns.to_csv(\"transactions.csv\", index=False)"
      ],
      "metadata": {
        "id": "5KYLgt9v_4us"
      },
      "execution_count": 9,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        " #experiment dataframe\n",
        "\n",
        "experiment = pd.DataFrame({\"user_id\": range(1, 3001),\n",
        "\n",
        "                           \"group\": rng.choice([\"A\", \"B\"], 3000)})\n",
        "\n",
        "is_b = experiment[\"group\"] == \"B\"\n",
        "\n",
        "experiment[\"converted\"] = np.where(is_b, rng.random(3000) < 0.14,\n",
        "\n",
        "                                   rng.random(3000) < 0.11).astype(int)\n",
        "\n",
        "experiment.to_csv(\"experiment.csv\", index=False)"
      ],
      "metadata": {
        "id": "pM5tFWUqADTb"
      },
      "execution_count": 10,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "TvA_jsYaAP5h"
      },
      "execution_count": 10,
      "outputs": []
    }
  ]
}