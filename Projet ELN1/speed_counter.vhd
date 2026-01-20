----------------------------------------------------------------------------------
-- Company: 
-- Engineer: HERY / VALLADON - B217 - POSTE 11
-- 
-- Create Date:    10:53:37 12/09/2021 
-- Design Name: 
-- Module Name:    speed_counter - Behavioral 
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

entity speed_counter is
    Port ( anemometer : in  STD_LOGIC;
           clock : in  STD_LOGIC;
           wind_speed : out  STD_LOGIC_VECTOR (19 downto 0));
end speed_counter;

architecture Behavioral of speed_counter is

component counter_5bit
    Port ( counter_ena : in  STD_LOGIC;
           counter_rst : in  STD_LOGIC;
           clock : in  STD_LOGIC;
           speed_code : out  STD_LOGIC_VECTOR (4 downto 0));
end component;

component freq_divider
    Port ( clock : in  STD_LOGIC;
           counter_rst : out  STD_LOGIC);
end component;

component risingedge_detector 
    Port ( anemometer : in  STD_LOGIC;
           clock : in  STD_LOGIC;
           counter_ena : out  STD_LOGIC);
end component;

COMPONENT transcoder_speed
    PORT(
         speed_code : IN  std_logic_vector(4 downto 0);
         wind_speed : OUT  std_logic_vector(19 downto 0)
        );
END COMPONENT;

signal counter_rst_int, counter_ena_int : std_logic;
signal speed_code_int : std_logic_vector (4 downto 0);

begin

U1: counter_5bit PORT MAP (
          counter_ena => counter_ena_int,
          counter_rst => counter_rst_int,
			 clock => clock,
			 speed_code => speed_code_int
        );
		  
U2: transcoder_speed PORT MAP (
          speed_code => speed_code_int,
          wind_speed => wind_speed
        );

U3: risingedge_detector PORT MAP (
          clock => clock,
          counter_ena => counter_ena_int,
			 anemometer => anemometer
        );

U4: freq_divider PORT MAP (
          clock => clock,
          counter_rst => counter_rst_int
        );

end Behavioral;

