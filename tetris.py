import pygame
import random

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)

# Tetris colors for each piece
COLORS = [
    (0, 255, 255),   # Cyan - I piece
    (0, 0, 255),    # Blue - J piece
    (255, 165, 0),  # Orange - L piece
    (255, 255, 0),  # Yellow - O piece
    (0, 255, 0),    # Green - S piece
    (128, 0, 128),  # Purple - T piece
    (255, 0, 0),    # Red - Z piece
]

# Tetris shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]],  # L
    [[1, 1], [1, 1]],  # O
    [[0, 1, 1], [1, 1, 0]],  # S
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 1, 0], [0, 1, 1]],  # Z
]

# Board dimensions
BOARD_WIDTH = 10
BOARD_HEIGHT = 20
BLOCK_SIZE = 30

# Calculate board offset to center it
BOARD_OFFSET_X = (SCREEN_WIDTH - BOARD_WIDTH * BLOCK_SIZE) // 2 - 50
BOARD_OFFSET_Y = (SCREEN_HEIGHT - BOARD_HEIGHT * BLOCK_SIZE) // 2

# Create screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tetris")

# Font
font = pygame.font.Font(None, 36)

class Piece:
    def __init__(self, x, y, shape_index):
        self.x = x
        self.y = y
        self.shape = SHAPES[shape_index]
        self.color = COLORS[shape_index]
        self.rotation = 0

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

class Tetris:
    def __init__(self):
        self.board = [[BLACK for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.game_over = False
        self.score = 0
        self.level = 1
        self.lines_cleared = 0

    def new_piece(self, shape_index=None):
        if shape_index is None:
            shape_index = random.randint(0, len(SHAPES) - 1)
        return Piece(BOARD_WIDTH // 2 - 2, 0, shape_index)

    def valid_move(self, piece, dx=0, dy=0):
        for y, row in enumerate(piece.shape):
            for x, cell in enumerate(row):
                if cell:
                    new_x = piece.x + x + dx
                    new_y = piece.y + y + dy
                    if new_x < 0 or new_x >= BOARD_WIDTH or new_y >= BOARD_HEIGHT:
                        return False
                    if new_y >= 0 and self.board[new_y][new_x] != BLACK:
                        return False
        return True

    def lock_piece(self):
        for y, row in enumerate(self.current_piece.shape):
            for x, cell in enumerate(row):
                if cell:
                    pos_y = self.current_piece.y + y
                    pos_x = self.current_piece.x + x
                    if pos_y >= 0:
                        self.board[pos_y][pos_x] = self.current_piece.color
        self.clear_lines()
        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        if not self.valid_move(self.current_piece):
            self.game_over = True

    def clear_lines(self):
        lines = 0
        for y in range(BOARD_HEIGHT):
            if all(cell != BLACK for cell in self.board[y]):
                lines += 1
                del self.board[y]
                self.board.insert(0, [BLACK for _ in range(BOARD_WIDTH)])
        if lines > 0:
            self.score += lines * 100 * lines
            self.lines_cleared += lines
            self.level = self.lines_cleared // 10 + 1

    def move(self, dx, dy):
        if self.valid_move(self.current_piece, dx, dy):
            self.current_piece.x += dx
            self.current_piece.y += dy
            return True
        return False

    def rotate_piece(self):
        old_shape = self.current_piece.shape
        self.current_piece.rotate()
        if not self.valid_move(self.current_piece):
            self.current_piece.shape = old_shape

    def draw(self):
        screen.fill(BLACK)

        # Draw board
        for y in range(BOARD_HEIGHT):
            for x in range(BOARD_WIDTH):
                pygame.draw.rect(screen, self.board[y][x],
                               (BOARD_OFFSET_X + x * BLOCK_SIZE,
                                BOARD_OFFSET_Y + y * BLOCK_SIZE,
                                BLOCK_SIZE - 1, BLOCK_SIZE - 1))

        # Draw current piece
        if not self.game_over:
            for y, row in enumerate(self.current_piece.shape):
                for x, cell in enumerate(row):
                    if cell:
                        pygame.draw.rect(screen, self.current_piece.color,
                                       (BOARD_OFFSET_X + (self.current_piece.x + x) * BLOCK_SIZE,
                                        BOARD_OFFSET_Y + (self.current_piece.y + y) * BLOCK_SIZE,
                                        BLOCK_SIZE - 1, BLOCK_SIZE - 1))

        # Draw border
        pygame.draw.rect(screen, WHITE,
                        (BOARD_OFFSET_X - 2, BOARD_OFFSET_Y - 2,
                         BOARD_WIDTH * BLOCK_SIZE + 4, BOARD_HEIGHT * BLOCK_SIZE + 4), 2)

        # Draw UI
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        level_text = font.render(f"Level: {self.level}", True, WHITE)
        screen.blit(score_text, (BOARD_OFFSET_X + BOARD_WIDTH * BLOCK_SIZE + 30, BOARD_OFFSET_Y))
        screen.blit(level_text, (BOARD_OFFSET_X + BOARD_WIDTH * BLOCK_SIZE + 30, BOARD_OFFSET_Y + 40))

        # Draw next piece preview
        preview_x = BOARD_OFFSET_X + BOARD_WIDTH * BLOCK_SIZE + 30
        preview_y = BOARD_OFFSET_Y + 100
        pygame.draw.rect(screen, GRAY, (preview_x, preview_y, 6 * BLOCK_SIZE, 5 * BLOCK_SIZE), 1)
        preview_label = font.render("Next:", True, WHITE)
        screen.blit(preview_label, (preview_x - 30, preview_y - 30))

        # Draw next piece in preview area
        if not self.game_over:
            preview_offset_x = preview_x + BLOCK_SIZE
            preview_offset_y = preview_y + BLOCK_SIZE
            for y, row in enumerate(self.next_piece.shape):
                for x, cell in enumerate(row):
                    if cell:
                        pygame.draw.rect(screen, self.next_piece.color,
                                       (preview_offset_x + x * BLOCK_SIZE,
                                        preview_offset_y + y * BLOCK_SIZE,
                                        BLOCK_SIZE - 1, BLOCK_SIZE - 1))

        if self.game_over:
            game_over_text = font.render("GAME OVER", True, WHITE)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(game_over_text, text_rect)

        pygame.display.flip()

def main():
    clock = pygame.time.Clock()
    game = Tetris()

    fall_time = 0
    fall_speed = 500
    soft_drop_speed = 50

    running = True
    while running:
        fall_time += clock.get_rawtime()
        clock.tick()

        if not game.game_over:
            # Check if down key is held for soft drop
            keys = pygame.key.get_pressed()
            current_fall_speed = soft_drop_speed if keys[pygame.K_DOWN] else max(100, 500 - (game.level - 1) * 50)

            if fall_time >= current_fall_speed:
                fall_time = 0
                if not game.move(0, 1):
                    game.lock_piece()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if not game.game_over:
                    if event.key == pygame.K_LEFT:
                        game.move(-1, 0)
                    elif event.key == pygame.K_RIGHT:
                        game.move(1, 0)
                    elif event.key == pygame.K_DOWN:
                        game.move(0, 1)
                    elif event.key == pygame.K_UP:
                        game.rotate_piece()
                else:
                    if event.key == pygame.K_r:
                        game = Tetris()

        game.draw()

    pygame.quit()

if __name__ == "__main__":
    main()
