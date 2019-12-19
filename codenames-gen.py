#codenames-gen.py
from board import board
from fpdf import FPDF

# generation
board_size = 7

# pdf appearance
initial_offset = (30, 20)
board_separation = 20
cell_offset = 1.5
cell_size = 8
# cell colors:
# 0 = bystander
# 1 = agent
# 2 = assassin
colors = [(230, 200, 80), (70, 170, 20), (20, 20, 20)]

def generate_board():
    board_a = board(board_size)
    board_a.randomize_duett()
    board_b = board_a.generate_pair_duett()

    return board_a.two_dimensional(), board_b.two_dimensional()

def print_board(pdf, position, board):
    for x in range(board_size):
        for y in range(board_size):
            cell_type = board[x][y]
            cell_x = position[0] + x * (cell_size + cell_offset)
            cell_y = position[1] + y * (cell_size + cell_offset)

            pdf.set_fill_color(colors[cell_type][0], colors[cell_type][1], colors[cell_type][2])
            pdf.rect(cell_x, cell_y, cell_size, cell_size, 'F')

def print_bbox(pdf, position, total_board_size):
    border_distance = board_separation / 2
    bbox_min = (position[0] - border_distance, position[1] - border_distance)
    bbox_max = (position[0] + 2 * total_board_size + 1.5 * board_separation,
                position[1] + total_board_size + border_distance)
    pdf.dashed_line(bbox_min[0], bbox_min[1], bbox_max[0], bbox_min[1])
    pdf.dashed_line(bbox_min[0], bbox_max[1], bbox_max[0], bbox_max[1])
    pdf.dashed_line(bbox_min[0], bbox_min[1], bbox_min[0], bbox_max[1])
    pdf.dashed_line((bbox_min[0] + bbox_max[0])/2, bbox_min[1], (bbox_min[0] + bbox_max[0])/2, bbox_max[1])
    pdf.dashed_line(bbox_max[0], bbox_min[1], bbox_max[0], bbox_max[1])

def print_boards(pdf, offset_y):
    # create random board setup
    board_a, board_b = generate_board()
    total_board_size = board_size * (cell_size + cell_offset)
    current_offset_a = (initial_offset[0], initial_offset[1] + offset_y)
    current_offset_b = (initial_offset[0] + total_board_size + board_separation, initial_offset[1] + offset_y)

    print_board(pdf, current_offset_a , board_a)
    print_board(pdf, current_offset_b, board_b)
    print_bbox(pdf, current_offset_a, total_board_size)



def create_pdf(filename, count):
    pdf = FPDF()
    pdf.add_page()

    offset_y = 0
    bbox_height = board_size * (cell_size + cell_offset) + board_separation

    for i in range(count):
        print_boards(pdf, offset_y)
        if offset_y + bbox_height + initial_offset[1] > pdf.h - pdf.b_margin:
            pdf.add_page()
            offset_y = 0
        else:
            offset_y += bbox_height

    pdf.output(filename)


if __name__ == '__main__':

    filename = './test.pdf'
    number_of_boards = 1024


    # write board to pdf
    create_pdf(filename, number_of_boards)