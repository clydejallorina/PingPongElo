import argparse

from rating import *
from graph import *

if __name__ == "__main__":
    pd.options.display.float_format = '{:.0f}'.format
    parser = argparse.ArgumentParser(
        description="Generate Elo/Glicko2 data for a given set of CSV data",
    )
    # CSV
    parser.add_argument("csv")
    
    parser.add_argument(
        "-r", "--rating",
        choices=[e.value for e in RatingSystem],
        default=RatingSystem.GLICKO_2.value,
        help="Which rating system to use (ELO or GLICKO2), Glicko-2 by default",
    )
    
    parser.add_argument(
        "-p", "--plot",
        action="store_true",
        help="Whether to display plots for the rating system",
    )
    
    parser.add_argument(
        "-s", "--save-plot",
        action="store_true",
        help="Whether to save plots to disk (stored in ./graphs/)",
    )
    
    parser.add_argument(
        "--player",
        action="append",
        default=[],
        help="Only display stats for this specific player",
    )
    
    args = parser.parse_args()
    rating = args.rating
    plot = args.plot
    save_plot = args.save_plot
    players = args.player
    
    csv = read_csv(args.csv)
    processed_csv = process_csv(csv)
    
    model = generate_ratings_model(processed_csv, rating)
    
    show_plot_for_players(model, players, save_plot, plot)
    
    print_sorted_ratings(model)
