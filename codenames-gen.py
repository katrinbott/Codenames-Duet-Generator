#codenames-gen.py
from board import board
from fpdf import FPDF

# generation
board_size = 5

# pdf appearance
initial_offset = (30, 20)
board_separation = 20
cell_offset = 1.5
cell_size = 8
# cell colors:
# 0 = bystander
# 1 = agent
# 2 = assassin
colors = [(213, 193, 150), (19, 155, 78), (7, 2, 1)]

def generate_board():
    board_a = board(board_size)
    board_a.randomize_duett()
    board_b = board_a.generate_pair_duett()

    return board_a.two_dimensional(), board_b.two_dimensional_mirror()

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


def pdf_set_title(pdf, title):
    pdf.set_title(title)
    pdf.set_font('Helvetica', 'B', 16)
    pdf.set_xy(0, initial_offset[1])
    pdf.cell(pdf.w, 5, title , 0, 2, 'C')

def create_pdf(filename, count):
    pdf = FPDF()
    pdf.add_page()

    offset_y = 0
    bbox_length = board_size * (cell_size + cell_offset) + board_separation

    offset_y += bbox_length
    for i in range(count):
        print_boards(pdf, offset_y)
        if offset_y + bbox_length + initial_offset[1] > pdf.h - pdf.b_margin:
            pdf.add_page()
            offset_y = 0            

    pdf.output(filename+".pdf")


def create_ab_pdf(filename, count):
    pdf_a = FPDF()
    pdf_b = FPDF()
    pdf_a.add_page()
    pdf_b.add_page()
    pdf_set_title(pdf_a, "Board A")
    pdf_set_title(pdf_b, "Board B")
    pdf_a.set_font('Helvetica', '', 12)
    pdf_b.set_font('Helvetica', '', 12)
    
    offset_y = 10
    textcell_size = 5
    bbox_length = board_size * (cell_size + cell_offset) + board_separation/2
    total_board_size = board_size * (cell_size + cell_offset)
    
    for i in range(count):
        board_a, board_b = generate_board()
        text_offset_x, text_offset_y = (initial_offset[0], initial_offset[1] + offset_y)
        current_offset = (pdf_a.w/2 - total_board_size/2, initial_offset[1] + offset_y)
      
       
        pdf_a.set_xy(0, text_offset_y)
        pdf_a.cell(pdf_a.w,  textcell_size, str(i)+"." , 0, 2, 'C')
        pdf_b.set_xy(0, text_offset_y)
        pdf_b.cell(pdf_a.w,  textcell_size, str(i)+"." , 0, 2, 'C')
        
        offset_y += textcell_size*1.25
               
        current_offset = (pdf_a.w/2 - total_board_size/2, initial_offset[1] + offset_y)
      
        
        print_board(pdf_a, current_offset , board_a)
        print_board(pdf_b, current_offset, board_b)
       
        offset_y += bbox_length
        if offset_y + bbox_length + initial_offset[1] > pdf_a.h - pdf_a.b_margin:
            pdf_a.add_page()
            pdf_b.add_page()
            offset_y = 0

    pdf_a.output(filename+"_a.pdf")
    pdf_b.output(filename+"_b.pdf")


if __name__ == '__main__':

    filename = './test'
    number_of_boards = 128


    # write board to pdf
    create_pdf(filename, number_of_boards)
    create_ab_pdf(filename, number_of_boards)

