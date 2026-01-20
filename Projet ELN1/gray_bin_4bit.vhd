----------------------------------------------------------------------------------
-- Company: 
-- Engineer: HERY, VALLADON - B217 - POSTE 11
-- 
-- Create Date:    08:40:37 12/09/2021 
-- Design Name: 
-- Module Name:    gray_bin_4bit - Behavioral 
-- Project Name: 
-- Target Devices: 
-- Tool versions: 
-- Description: 
--
-- Dependencies: 
--
-- Revision: 
-- Revision 0.01 - File Created
-- Additional Comments: 
--
----------------------------------------------------------------------------------
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

-- Uncomment the following library declaration if using
-- arithmetic functions with Signed or Unsigned values
--use IEEE.NUMERIC_STD.ALL;

-- Uncomment the following library declaration if instantiating
-- any Xilinx primitives in this code.
--library UNISIM;
--use UNISIM.VComponents.all;

entity gray_bin_4bit is
    Port ( weathercock : in  STD_LOGIC_vector(3 downto 0);
           binary_code : out  STD_LOGIC_vector(3 downto 0));
end gray_bin_4bit;

architecture Behavioral of gray_bin_4bit is

signal b3_int : std_logic;
signal b2_int : std_logic;
signal b1_int : std_logic;

begin

b3_int <= weathercock(3);
binary_code(3) <= b3_int;
b2_int <= weathercock(2) XOR b3_int;
binary_code(2) <= b2_int;
b1_int <= weathercock(1) XOR b2_int;
binary_code(1) <= b1_int;
binary_code(0) <= weathercock(0) XOR b1_int;

end Behavioral;

